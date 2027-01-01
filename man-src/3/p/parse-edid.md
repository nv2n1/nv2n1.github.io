---
title: "Parse::EDID(3)"
name: "parse-edid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-edid/"
description: "Parse::EDID – Extended display identification data (EDID) parser"
---

<p>Parse::EDID – Extended display identification data (EDID) parser</p> <h2>DESCRIPTION</h2>
<p>This module provides some function to parse Extended Display Identification Data binary data structures.</p>
<p>Extended Display Identification Data (EDID) is a metadata format for display devices to describe their capabilities to a video source. The data format is defined by a standard published by the Video Electronics Standards Association (VESA).</p> <h2>FUNCTIONS</h2> <h3>parse_edid($raw_edid)</h3>
<p>Parse the raw binary edid data, as a string, and return a corresponding data structure, as an hashref.</p> <h3>check_parsed_edid($edid)</h3>
<p>Check the data structure, and return an error message if anything is wrong, an empty string otherwise.</p> <h3>find_edid_in_string($string)</h3>
<p>Extract raw binary edid data from another tool text output, such as xrandr --prop.</p> <h2>LICENSE</h2>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
