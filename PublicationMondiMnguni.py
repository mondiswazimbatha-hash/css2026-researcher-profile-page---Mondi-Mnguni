# -*- coding: utf-8 -*-
"""
Created on Fri Jan 30 15:36:43 2026

@author: UJ
"""

import pandas as pd

# Example data
data = {
"Author": ["Mondi Mnguni, Tebello Ntsiki Don Mathaba"],
"Year": [2024],
"Title": ["Challenges in smart meter deployment : a qualitative case study analysis"],
"Journal": ["Open Access"],

}

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("publications.csv", index=False)