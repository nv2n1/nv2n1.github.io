---
title: "ncl_ngwsym(3)"
name: "ncl_ngwsym"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncl_ngwsym/"
description: "NGWSYM - Draws a symbol from the standard WMO/NOAA meteorological fonts by reference to the font name and symbol number within that font."
---

NGWSYM - Draws a symbol from the standard WMO/NOAA meteorological fonts by reference to the font name and symbol number within that font.

<h2>Synopsis</h2>

CALL NGWSYM(FTYPE,NUM,X,Y,SIZE,ICOLOR,IALT)

<h2>C-Binding Synopsis</h2>

#include &lt;ncarg/ncargC.h&gt; 

 void c_ngwsym(char *ftype, int num, float x, float y, 
 float size, int icolor, int ialt)

<h2>Description</h2>

<dl><dt>FTYPE
</dt><dd>(an input parameter of type CHARACTER) specifying the desired font. Legal values are:
</dd><dl><dl><dt>'WW'
</dt><dd>- Present weather.
</dd><dt>'C'
</dt><dd>- Cloud types.
</dd><dt>'CL'
</dt><dd>- Low clouds.
</dd><dt>'CM'
</dt><dd>- Medium clouds.
</dd><dt>'CH'
</dt><dd>- High clouds.
</dd><dt>'W'
</dt><dd>- Past weather.
</dd><dt>'N'
</dt><dd>- Sky cover.
</dd><dt>'a'
</dt><dd>- Pressure tendency.</dd></dl></dl><dt>NUM
</dt><dd>(an input parameter of type INTEGER) specifying the number of the desired symbol within the specified font.
</dd><dt>X
</dt><dd>(an input parameter of type REAL) specifying the X coordinate position, in world coordinates, where the symbol is to be positioned. This X position marks the horizontal center of the symbol.
</dd><dt>Y
</dt><dd>(an input parameter of type REAL) specifying the Y coordinate position, in world coordinates, where the symbol is to be positioned. This Y position marks the vertical center of the symbol.
</dd><dt>SIZE
</dt><dd>(an input parameter of type REAL) the value of which is the height, in world coordinates, of the symbol.
</dd><dt>ICOLOR
</dt><dd>(an input parameter of type INTEGER) the value of which is the GKS color index specifying what color the symbol will be.
</dd><dt>IALT
</dt><dd>(an input parameter of type INTEGER) indicating whether an alternate representation for the specified symbol is to be used. If IALT=1, then the alternate symbol for the one specified is drawn. This applies only to a few symbols such as numbers 7, 93, 94, 95, 97 in the WW font and number 3 in the W font.</dd></dl>

<h2>C-Binding Description</h2>

The C binding argument descriptions are the same as the FORTRAN argument descriptions.

<h2>Usage</h2>

This function simply looks up the appropriate symbol in either font 36 or 37 of Plotchar and uses Plotchar to draw the symbol. 

 To produce a table of all the weather symbols broken down by font and symbol number, execute &quot;ncargex fngwsym&quot;. 

 For the WW (present weather) font, the descriptions for the symbols are: 

<dl><dt> 0
</dt><dd>Cloud development NOT observed or NOT observable during past hour
</dd><dt> 1
</dt><dd>Clouds generally dissolving or becoming less developed during past hour
</dd><dt> 2
</dt><dd>State of sky on the whole unchanged during past hour
</dd><dt> 3
</dt><dd>Clouds generally forming or developing during past hour
</dd><dt> 4
</dt><dd>Visibility reduced by smoke
</dd><dt> 5
</dt><dd>Haze
</dd><dt> 6
</dt><dd>Widespread dust in suspension in the air, NOT raised by wind, at time of observation
</dd><dt> 7
</dt><dd>Dust or sand raised by wind at time of observation
</dd><dt> 8
</dt><dd>Well-developed dust whirl(s) within past hour
</dd><dt> 9
</dt><dd>Dust storm or sandstorm within sight of or at station during past hour
</dd><dt> 10
</dt><dd>Light fog (mist)
</dd><dt> 11
</dt><dd>Patches of shallow fog at station, NOT deeper than 6 feet on land
</dd><dt> 12
</dt><dd>More or less continuous shallow fog at station, NOT deeper than 6 feet on land
</dd><dt> 13
</dt><dd>Lightning visible, no thunder heard
</dd><dt> 14
</dt><dd>Precipitation within sight, but NOT reaching the ground
</dd><dt> 15
</dt><dd>Precipitation within sight, reaching the ground but distant from station
</dd><dt> 16
</dt><dd>Precipitation within sight, reaching the ground, near to but NOT at station
</dd><dt> 17
</dt><dd>Thunderstorm, but no precipitation at the station
</dd><dt> 18
</dt><dd>Squall(s) within sight during past hour or at time of observation
</dd><dt> 19
</dt><dd>Funnel cloud(s) within sight of station at time of observation
</dd><dt> 20
</dt><dd>Drizzle (NOT freezing) or snow grains (NOT falling as showers) during past hour, but NOT at time of observation
</dd><dt> 21
</dt><dd>Rain (NOT freezing and not falling as showers) during past hour, but NOT at time of observation
</dd><dt> 22
</dt><dd>Snow (NOT falling as showers) during past hour, but NOT at time of observation
</dd><dt> 23
</dt><dd>Rain and snow or ice pellets (NOT falling as showers) during past hour, but NOT at time of observation
</dd><dt> 24
</dt><dd>Freezing drizzle or freezing rain (NOT falling as showers) during past hour, but NOT at time of observation
</dd><dt> 25
</dt><dd>Showers of rain during past hour, but NOT at time of observation
</dd><dt> 26
</dt><dd>Showers of snow or of rain and snow, during past hour, but NOT at time of observation
</dd><dt> 27
</dt><dd>Showers of hail or of hail and rain, during past hour, but NOT at time of observation
</dd><dt> 28
</dt><dd>Fog during past hour, but NOT at time of observation
</dd><dt> 29
</dt><dd>Thunderstorm (with or without precipitation) during past hour, but NOT at time of observation
</dd><dt> 30
</dt><dd>Slight or moderate dust storm or sandstorm, has decreased during past hour
</dd><dt> 31
</dt><dd>Slight or moderate dust storm or sandstorm, no appreciable change during past hour
</dd><dt> 32
</dt><dd>Slight or moderate dust storm or sandstorm has begun or increased during past hour
</dd><dt> 33
</dt><dd>Severe dust storm or sandstorm, has decreased during past hour
</dd><dt> 34
</dt><dd>Severe dust storm or sandstorm, no appreciable change during past hour
</dd><dt> 35
</dt><dd>Severe dust storm or sandstorm has begun or increased during past hour
</dd><dt> 36
</dt><dd>Slight or moderate drifting snow, generally low (less than 6 feet)
</dd><dt> 37
</dt><dd>Heavy drifting snow, generally low
</dd><dt> 38
</dt><dd>Slight or moderate blowing snow, generally high (more than 6 feet)
</dd><dt> 39
</dt><dd>Heavy blowing snow, generally high
</dd><dt> 40
</dt><dd>For or ice fog at distance at time of observation, but NOT at station during past hour
</dd><dt> 41
</dt><dd>Fog or ice fog in patches
</dd><dt> 42
</dt><dd>Fog or ice fog, sky discernible, has become thinner during past hour
</dd><dt> 43
</dt><dd>Fog or ice fog, sky NOT discernible, has become thinner during past hour
</dd><dt> 44
</dt><dd>Fog or ice fog, sky discernible, no appreciable change during past hour
</dd><dt> 45
</dt><dd>Fog or ice fog, sky NOT discernible, no appreciable change during past hour
</dd><dt> 46
</dt><dd>Fog or ice fog, sky discernible, has begun or become thicker during past hour
</dd><dt> 47
</dt><dd>Fog or ice fog, sky NOT discernible, has begun or become thicker during past hour
</dd><dt> 48
</dt><dd>Fog depositing rime, sky discernible
</dd><dt> 49
</dt><dd>Fog depositing rime, sky NOT discernible
</dd><dt> 50
</dt><dd>Intermittent drizzle (NOT freezing), slight at time of observation
</dd><dt> 51
</dt><dd>Continuous drizzle (NOT freezing), slight at time of observation
</dd><dt> 52
</dt><dd>Intermittent drizzle (NOT freezing), moderate at time of observation
</dd><dt> 53
</dt><dd>Continuous drizzle (NOT freezing), moderate at time of observation
</dd><dt> 54
</dt><dd>Intermittent drizzle (NOT freezing), heavy at time of observation
</dd><dt> 55
</dt><dd>Continuous drizzle (NOT freezing), heavy at time of observation
</dd><dt> 56
</dt><dd>Slight freezing drizzle
</dd><dt> 57
</dt><dd>Moderate or heavy freezing drizzle
</dd><dt> 58
</dt><dd>Drizzle and rain, slight
</dd><dt> 59
</dt><dd>Drizzle and rain, moderate or heavy
</dd><dt> 60
</dt><dd>Intermittent rain (NOT freezing), slight at time of observation
</dd><dt> 61
</dt><dd>Continuous rain (NOT freezing), slight at time of observation
</dd><dt> 62
</dt><dd>Intermittent rain (NOT freezing), moderate at time of observation
</dd><dt> 63
</dt><dd>Continuous rain (NOT freezing), moderate at time of observation
</dd><dt> 64
</dt><dd>Intermittent rain (NOT freezing), heavy at time of observation
</dd><dt> 65
</dt><dd>Continuous rain (NOT freezing), heavy at time of observation
</dd><dt> 66
</dt><dd>Slight freezing rain
</dd><dt> 67
</dt><dd>Moderate or heavy freezing rain
</dd><dt> 68
</dt><dd>Rain or drizzle and snow, slight
</dd><dt> 69
</dt><dd>Rain or drizzle and snow, moderate or heavy
</dd><dt> 70
</dt><dd>Intermittent fall of snowflakes, slight at time of observation
</dd><dt> 71
</dt><dd>Continuous fall of snowflakes, slight at time of observation
</dd><dt> 72
</dt><dd>Intermittent fall of snowflakes, moderate at time of observation
</dd><dt> 73
</dt><dd>Continuous fall of snowflakes, moderate at time of observation
</dd><dt> 74
</dt><dd>Intermittent fall of snowflakes, heavy at time of observation
</dd><dt> 75
</dt><dd>Continuous fall of snowflakes, heavy at time of observation
</dd><dt> 76
</dt><dd>Ice prisms (with or without fog)
</dd><dt> 77
</dt><dd>Snow grains (with or without fog)
</dd><dt> 78
</dt><dd>Isolated starlike snow crystals (with or without fog)
</dd><dt> 79
</dt><dd>Ice pellets or snow pellets
</dd><dt> 80
</dt><dd>Slight rain shower(s)
</dd><dt> 81
</dt><dd>Moderate or heavy rain shower(s)
</dd><dt> 82
</dt><dd>Violent rain shower(s)
</dd><dt> 83
</dt><dd>Slight shower(s) of rain and snow mixed
</dd><dt> 84
</dt><dd>Moderate or heavy shower(s) of rain and snow mixed
</dd><dt> 85
</dt><dd>Slight snow shower(s)
</dd><dt> 86
</dt><dd>Moderate or heavy snow shower(s)
</dd><dt> 87
</dt><dd>Slight shower(s) of snow pellets, or ice pellets with or without rain, or rain and snow mixed
</dd><dt> 88
</dt><dd>Moderate or heavy shower(s) of snow pellets, or ice pellets, or ice pellets with or without rain or rain and snow mixed
</dd><dt> 89
</dt><dd>Slight shower(s) of hail, with or without rain or rain and snow mixed, not associated with thunder
</dd><dt> 90
</dt><dd>Moderate or heavy shower(s) of hail, with or without rain, or rain and snow mixed, not associated with thunder
</dd><dt> 91
</dt><dd>Slight rain at time of observation; thunderstorm during past hour, but NOT at time of observation
</dd><dt> 92
</dt><dd>Moderate or heavy rain at time of observation; thunderstorm during past hour, but NOT at time of observation
</dd><dt> 93
</dt><dd>Slight snow, or rain and snow mixed, or hail at time of observation; thunderstorm during past hour, but NOT at time of observation
</dd><dt> 94
</dt><dd>Moderate or heavy snow, or rain and snow mixed, or hail at time of observation; thunderstorm during past hour, but NOT at time of observation
</dd><dt> 95
</dt><dd>Slight or moderate thunderstorm without hail, but with rain and/or snow at time of observation
</dd><dt> 96
</dt><dd>Slight or moderate thunderstorm, with hail at time of observation
</dd><dt> 97
</dt><dd>Heavy thunderstorm, without hail, but with rain and/or snow at time of observation
</dd><dt> 98
</dt><dd>Thunderstorm combined with dust storm or sandstorm at time of observation
</dd><dt> 99
</dt><dd>Heavy thunderstorm with hail at time of observation 
</dd><dt>For the C (cloud types) font:
</dt><dt> 0
</dt><dd>Ci - Cirrus
</dd><dt> 1
</dt><dd>Cc - Cirrocumulus
</dd><dt> 2
</dt><dd>Cs - Cirrostratus
</dd><dt> 3
</dt><dd>Ac - Altocumulus
</dd><dt> 4
</dt><dd>As - Altostratus
</dd><dt> 5
</dt><dd>Ns - Nimbostratus
</dd><dt> 6
</dt><dd>Sc - Stratocumulus
</dd><dt> 7
</dt><dd>St - Stratus
</dd><dt> 8
</dt><dd>Cu - Cumulus
</dd><dt> 9
</dt><dd>Cb - Cumulonimbus 
</dd><dt>For the CL (low clouds) font:
</dt><dt> 0
</dt><dd>not defined
</dd><dt> 1
</dt><dd>Cu of fair weather, little vertical development and seemingly flattened
</dd><dt> 2
</dt><dd>Cu of considerable development, generally towering, with or without other Cu or Sc bases all at same level
</dd><dt> 3
</dt><dd>Cb with tops lacking clear-cut outlines, but distinctly not cirriform or anvil-shaped; with or without Cu, Sc, St
</dd><dt> 4
</dt><dd>Sc formed by spreading out of Cu; Cu often present also
</dd><dt> 5
</dt><dd>Sc not formed by spreading out of Cu
</dd><dt> 6
</dt><dd>St or StFra (stratus fractus), but no StFra of bad weather
</dd><dt> 7
</dt><dd>StFra and/or CuFra of bad weather (scud)
</dd><dt> 8
</dt><dd>Cu and Sc (not formed by spreading out of Cu) with bases at different levels
</dd><dt> 9
</dt><dd>Cb having clearly fibrous (cirriform) top, often anvil-shaped, with or without Cu, Sc, St, or scud 
</dd><dt>For the CM (medium clouds) font:
</dt><dt> 0
</dt><dd>not defined
</dd><dt> 1
</dt><dd>Thin As (most of cloud layer semitransparent)
</dd><dt> 2
</dt><dd>Thick As, greater part sufficiently dense to hide sun (or moon), or Ns
</dd><dt> 3
</dt><dd>Thin Ac, mostly semitransparent: cloud elements not changing much and at a single level
</dd><dt> 4
</dt><dd>Thin Ac in patches; cloud elements continually changing and/or occurring at more than one level
</dd><dt> 5
</dt><dd>Thin Ac in bands or in a layer gradually spreading over sky and usually thickening as a whole
</dd><dt> 6
</dt><dd>Ac formed by the spreading out of Cu or Cb
</dd><dt> 7
</dt><dd>Double-layered Ac, or a thick layer of Ac, not increasing; or Ac with As and/or Ns
</dd><dt> 8
</dt><dd>Ac in the form of Cu-shaped tufts or Ac with turrets
</dd><dt> 9
</dt><dd>Ac of a chaotic sky, usually at different levels; patches of dense Ci are usually present also 
</dd><dt>For the CH (high clouds) font:
</dt><dt> 0
</dt><dd>not defined
</dd><dt> 1
</dt><dd>Filaments of Ci, or &quot;mares tails,&quot; scattered and not increasing
</dd><dt> 2
</dt><dd>Dense Ci in patches or twisted sheaves, usually not increasing, sometimes like remains of Cb; or towers or tufts
</dd><dt> 3
</dt><dd>Dense Ci, often anvil-shaped, derived from or associated with Cb
</dd><dt> 4
</dt><dd>Ci, often hook-shaped, gradually spreading over the sky and usually thickening as a whole
</dd><dt> 5
</dt><dd>Ci and Cs, often in converging bands, or Cs alone; generally overspreading and growing denser; the continuous layer not reaching 45 degree altitude
</dd><dt> 6
</dt><dd>Ci and Cs, often in converging bands, or Cs alone; generally overspreading and growing denser; the continuous layer exceeding 45 degree altitude
</dd><dt> 7
</dt><dd>Veil of Cs covering the entire sky
</dd><dt> 8
</dt><dd>Cs not increasing and not covering entire sky
</dd><dt> 9
</dt><dd>Cc alone or Cc with some Ci or Cs, but the Cc being the main cirriform cloud 
</dd><dt>For the W (past weather) font:
</dt><dt> 0
</dt><dd>Clear or few clouds [no associated symbol]
</dd><dt> 1
</dt><dd>Partly cloudy (scattered) or variable sky [no associated symbol]
</dd><dt> 2
</dt><dd>Cloudy (broken) or overcast [no associated symbol]
</dd><dt> 3
</dt><dd>Sandstorm or dust storm, or drifting or blowing snow
</dd><dt> 4
</dt><dd>Fog, ice fog, thick haze or thick smoke
</dd><dt> 5
</dt><dd>Drizzle
</dd><dt> 6
</dt><dd>Rain
</dd><dt> 7
</dt><dd>Snow, or rain and snow mixed, or ice pellets
</dd><dt> 8
</dt><dd>Shower(s)
</dd><dt> 9
</dt><dd>Thunderstorm, with or without precipitation 
</dd><dt>For the N (sky cover) font:
</dt><dt> 0
</dt><dd>No clouds
</dd><dt> 1
</dt><dd>One-tenth or less
</dd><dt> 2
</dt><dd>Two-tenths or three-tenths
</dd><dt> 3
</dt><dd>Four-tenths
</dd><dt> 4
</dt><dd>Five-tenths
</dd><dt> 5
</dt><dd>Six-tenths
</dd><dt> 6
</dt><dd>Seven-tenths or eight tenths
</dd><dt> 7
</dt><dd>Nine-tenths or overcast with openings
</dd><dt> 8
</dt><dd>Completely overcast (ten-tenths)
</dd><dt> 9
</dt><dd>Sky obscured 
</dd><dt>For the a (pressure tendency) font:
</dt><dt> 0
</dt><dd>Rising, then falling; same as or higher than 3 hours ago
</dd><dt> 1
</dt><dd>Rising, then steady; or rising, then rising more slowly
</dd><dt> 2
</dt><dd>Rising steadily, or unsteadily
</dd><dt> 3
</dt><dd>Falling or steady, then rising; or rising, then rising more rapidly
</dd><dt> 4
</dt><dd>Steady; same as 3 hours ago
</dd><dt> 5
</dt><dd>Falling, then rising; same as or lower than 3 hours ago
</dd><dt> 6
</dt><dd>Falling, then steady; or falling, then falling more slowly
</dd><dt> 7
</dt><dd>Falling steadily, or unsteadily
</dd><dt> 8
</dt><dd>Steady or rising, then falling; or falling, then falling more rapidly
</dd><dt> 9
</dt><dd>not defined</dd></dl>

<h2>Examples</h2>

<dl><dt>CALL NGWSYM('N',5,.5,.5,.25,1,0)
</dt><dd>Plots the symbol for six-tenths cloud cover at position (.5,.5) and height .25 in the foreground color.
</dd><dt>CALL NGWSYM('a',6,.2,.8,.3,1,0)
</dt><dd>Plots the symbol for barometric pressure that is falling then steady.
</dd><dt>CALL NGWSYM('WW',95,.5,.5,.2,1,1)
</dt><dd>Plots the alternate symbol for slight or moderate thunderstorm without hail. 
 Use the ncargex command to see the following relevant example: fngwsym.</dd></dl>

<h2>Access</h2>

To use NGWSYM or c_ngwsym, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

<h2>Messages</h2>

If an illegal font, or symbol number within a font, is requested, then a warning is issued.

<h2>See Also</h2>

Online: plotchar(3NCARG), ncarg_cbind(3NCARG) 

 Hardcopy: NCAR Graphics Fundamentals, UNIX Version

<h2>Copyright</h2>

Copyright (C) 1987-2009 
 University Corporation for Atmospheric Research 
 The use of this Software is governed by a License Agreement.
