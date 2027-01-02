---
title: "create_shapefiles_from_schedule(1)"
name: "create_shapefiles_from_schedule"
section: "1"
letter: "c"
url: "/docs/linux/man/1-create_shapefiles_from_schedule/"
description: "create_shapefiles_from_schedule – create shapefiles for each Pass outline form XML schedule files"
---

<p>create_shapefiles_from_schedule – create shapefiles for each Pass outline form XML schedule files</p> <h2>DESCRIPTION</h2>
<p>Open the XML file with the scheduled satellite pass plan, and create shapefiles for each Pass outline assuming the instrument as provided in the INSTRUMENTS dictionary.</p>
<dl> 
<dt>usage: create_shapefiles_from_schedule [-h] [-l LOG_CONFIG]</dt> 
 
<dt><b>-s</b> [LIST_OF_SATELLITES ...]</dt> 
<dd><b>-t</b> TLE_FILEPATH <b>-x</b> XML_FILEPATH [-o OUTPUT_DIR] [-v]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b>, <b>--log-config</b> LOG_CONFIG</dt> 
<dd>Log config file to use instead of the standard logging.</dd> 
<dt><b>-s</b>, <b>--satellites</b> [LIST_OF_SATELLITES ...]</dt> 
<dd>Complete file path to the TLE file to use.</dd> 
<dt><b>-t</b>, <b>--tle_filename</b> TLE_FILEPATH</dt> 
<dd>Complete file path to the TLE file to use.</dd> 
<dt><b>-x</b>, <b>--xml_filename</b> XML_FILEPATH</dt> 
<dd>Complete path to the XML satellite schedule file.</dd> 
<dt><b>-o</b>, <b>--output_dir</b> OUTPUT_DIR</dt> 
<dd>Complete path to the XML satellite schedule file.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbosity (between 1 and 2 occurrences with more leading to more verbose logging). WARN=0, INFO=1, DEBUG=2. This is overridden by the log config file if specified.</dd>
</dl>
