# Cricket Fielding Analysis Data Collection Objective:
# As a budding sports analyst with an interest in cricket, your task is to
# conduct a detailed fielding performance analysis for three players of
# your choice from any innings of a T20 match. This analysis will help to
# gauge individual fielding contributions and their impact on the team's
# defensive play. A detailed sample data and sample performance matrix
# is attached along the mail of task list.
# Dataset Features:
# - Match No.: Identifier for the match.
# - Innings: Which innings the data is being recorded for.
# - Team: The team in the field.
# - Player Name: The fielder involved in the action.
# - Ballcount: Sequence number of the ball in the over.
# - Position: Fielding position of the player at the time of the ball.
# - Short Description: Brief description of the fielding event.
# - Pick: Categorize the pick-up as clean pick, good throw, fumble, bad
# throw, catch, or drop catch.
# - Throw: Classify the throw as run out, missed stumping, missed run
# out, or stumping.
# - Runs: Enter the number of runs saved (+) or conceded (-) through the
# fielding effort.
# - Overcount: The over number in which the event occurred.
# - Venue: Location of the match.
# Performance Metrics Formula:
# To assess the fielding performance, use the following formula:
# PS=(CP×WCP)+(GT×WGT)+(C×WC)+(DC×WDC)+(ST×WST)+
# (RO×WRO )+(MRO×WMRO)+(DH×WDH)+RS
# Where:
# PS: Performance Score
# CP: Clean Picks
# GT: Good Throws
# C: Catches
# DC: Dropped Catches
# ST: Stumpings
# RO: Run Outs
# MRO: Missed Run Outs
# DH: Direct Hits
# RS: Runs Saved (positive for runs saved, negative for runs conceded)

import csv
from collections import defaultdict

# Performance Weights (typical values - adjust based on your performance matrix)
WEIGHTS = {
    'CP': 1.0,   # Clean Picks
    'GT': 2.0,   # Good Throws
    'C': 5.0,    # Catches
    'DC': -3.0,  # Dropped Catches (negative impact)
    'ST': 6.0,   # Stumpings
    'RO': 8.0,   # Run Outs
    'MRO': -2.0, # Missed Run Outs (negative impact)
    'DH': 3.0    # Direct Hits
}

class FieldingAnalysis:
    def __init__(self):
        self.fielding_data = []
        self.players = set()
    
    def add_fielding_event(self, match_no, innings, team, player_name, ballcount, 
                          position, short_description, pick, throw, runs, overcount, venue):
        """Add a fielding event to the dataset"""
        event = {
            'Match No.': match_no,
            'Innings': innings,
            'Team': team,
            'Player Name': player_name,
            'Ballcount': ballcount,
            'Position': position,
            'Short Description': short_description,
            'Pick': pick,
            'Throw': throw,
            'Runs': runs,
            'Overcount': overcount,
            'Venue': venue
        }
        self.fielding_data.append(event)
        self.players.add(player_name)
    
    def calculate_performance_score(self, player_name):
        """Calculate Performance Score for a player using the formula"""
        # Initialize counters
        CP = GT = C = DC = ST = RO = MRO = DH = 0
        RS = 0  # Runs Saved
        
        # Count events for this player
        for event in self.fielding_data:
            if event['Player Name'] != player_name:
                continue
            
            # Count Pick categories
            pick = event['Pick'].lower() if event['Pick'] else ''
            if 'clean pick' in pick:
                CP += 1
            elif 'good throw' in pick:
                GT += 1
            elif 'catch' in pick and 'drop' not in pick:
                C += 1
            elif 'drop' in pick or 'dropped' in pick:
                DC += 1
            elif 'fumble' in pick or 'bad throw' in pick:
                pass  # Negative events handled separately
            
            # Count Throw categories
            throw = event['Throw'].lower() if event['Throw'] else ''
            if 'stumping' in throw and 'missed' not in throw:
                ST += 1
            elif 'run out' in throw and 'missed' not in throw:
                RO += 1
            elif 'missed run out' in throw or 'missed stumping' in throw:
                MRO += 1
            
            # Count Direct Hits (typically in Short Description)
            desc = event['Short Description'].lower() if event['Short Description'] else ''
            if 'direct hit' in desc:
                DH += 1
            
            # Sum Runs Saved/Conceded
            try:
                RS += float(event['Runs']) if event['Runs'] else 0
            except (ValueError, TypeError):
                pass
        
        # Calculate Performance Score
        PS = (CP * WEIGHTS['CP']) + (GT * WEIGHTS['GT']) + (C * WEIGHTS['C']) + \
             (DC * WEIGHTS['DC']) + (ST * WEIGHTS['ST']) + (RO * WEIGHTS['RO']) + \
             (MRO * WEIGHTS['MRO']) + (DH * WEIGHTS['DH']) + RS
        
        return {
            'Player Name': player_name,
            'Clean Picks (CP)': CP,
            'Good Throws (GT)': GT,
            'Catches (C)': C,
            'Dropped Catches (DC)': DC,
            'Stumpings (ST)': ST,
            'Run Outs (RO)': RO,
            'Missed Run Outs (MRO)': MRO,
            'Direct Hits (DH)': DH,
            'Runs Saved (RS)': RS,
            'Performance Score (PS)': round(PS, 2)
        }
    
    def save_to_csv(self, filename='Task3/fielding_analysis.csv'):
        """Save fielding data to CSV file"""
        if not self.fielding_data:
            print("No data to save!")
            return
        
        fieldnames = ['Match No.', 'Innings', 'Team', 'Player Name', 'Ballcount', 
                     'Position', 'Short Description', 'Pick', 'Throw', 'Runs', 
                     'Overcount', 'Venue']
        
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.fielding_data)
        
        print(f"Data saved to {filename}")
    
    def save_performance_analysis(self, filename='Task3/performance_analysis.csv'):
        """Save performance scores to CSV file"""
        if not self.players:
            print("No players to analyze!")
            return
        
        performance_data = []
        for player in sorted(self.players):
            performance_data.append(self.calculate_performance_score(player))
        
        fieldnames = ['Player Name', 'Clean Picks (CP)', 'Good Throws (GT)', 
                     'Catches (C)', 'Dropped Catches (DC)', 'Stumpings (ST)', 
                     'Run Outs (RO)', 'Missed Run Outs (MRO)', 'Direct Hits (DH)', 
                     'Runs Saved (RS)', 'Performance Score (PS)']
        
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(performance_data)
        
        print(f"Performance analysis saved to {filename}")
    
    def print_performance_summary(self):
        """Print performance summary for all players"""
        print("\n" + "="*80)
        print("FIELDING PERFORMANCE ANALYSIS SUMMARY")
        print("="*80)
        
        for player in sorted(self.players):
            stats = self.calculate_performance_score(player)
            print(f"\n{stats['Player Name']}:")
            print(f"  Clean Picks: {stats['Clean Picks (CP)']}")
            print(f"  Good Throws: {stats['Good Throws (GT)']}")
            print(f"  Catches: {stats['Catches (C)']}")
            print(f"  Dropped Catches: {stats['Dropped Catches (DC)']}")
            print(f"  Stumpings: {stats['Stumpings (ST)']}")
            print(f"  Run Outs: {stats['Run Outs (RO)']}")
            print(f"  Missed Run Outs: {stats['Missed Run Outs (MRO)']}")
            print(f"  Direct Hits: {stats['Direct Hits (DH)']}")
            print(f"  Runs Saved: {stats['Runs Saved (RS)']}")
            print(f"  Performance Score: {stats['Performance Score (PS)']}")
        
        print("\n" + "="*80)


# Example usage with sample data
if __name__ == "__main__":
    analysis = FieldingAnalysis()
    
    # Sample data for three players in a T20 match
    # Player 1: Virat Kohli
    analysis.add_fielding_event(1, 1, "Team A", "Virat Kohli", 1, "Cover", 
                               "Fielded ball cleanly", "clean pick", "", 0, 1, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "Virat Kohli", 3, "Cover", 
                               "Caught the ball", "catch", "", 0, 1, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "Virat Kohli", 2, "Cover", 
                               "Good throw to wicket", "good throw", "run out", 2, 2, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "Virat Kohli", 4, "Cover", 
                               "Direct hit on stumps", "clean pick", "", 1, 3, "Wankhede Stadium")
    
    # Player 2: MS Dhoni
    analysis.add_fielding_event(1, 1, "Team A", "MS Dhoni", 1, "Wicketkeeper", 
                               "Stumping opportunity", "", "stumping", 0, 1, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "MS Dhoni", 5, "Wicketkeeper", 
                               "Missed stumping chance", "", "missed stumping", -1, 2, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "MS Dhoni", 2, "Wicketkeeper", 
                               "Caught behind", "catch", "", 0, 3, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "MS Dhoni", 6, "Wicketkeeper", 
                               "Good collection", "clean pick", "", 0, 4, "Wankhede Stadium")
    
    # Player 3: Ravindra Jadeja
    analysis.add_fielding_event(1, 1, "Team A", "Ravindra Jadeja", 1, "Point", 
                               "Dropped catch", "drop catch", "", -2, 1, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "Ravindra Jadeja", 3, "Point", 
                               "Direct hit run out", "clean pick", "run out", 3, 2, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "Ravindra Jadeja", 4, "Point", 
                               "Fielded and saved runs", "clean pick", "", 1, 3, "Wankhede Stadium")
    analysis.add_fielding_event(1, 1, "Team A", "Ravindra Jadeja", 5, "Point", 
                               "Missed run out chance", "good throw", "missed run out", -1, 4, "Wankhede Stadium")
    
    # Save data and generate analysis
    analysis.save_to_csv()
    analysis.save_performance_analysis()
    analysis.print_performance_summary()
    
    print("\nAnalysis complete! Check the CSV files for detailed data.")

