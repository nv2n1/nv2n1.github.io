---
title: "g.parser(1)"
name: "g-parser"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-parser/"
description: "g.parser – Provides full parser support for GRASS scripts."
---

<p><i></i><b>g.parser</b> - Provides full parser support for GRASS scripts.</p> <h2>KEYWORDS</h2>
<p>general, support, scripts</p> <h2>SYNOPSIS</h2>
<p>g.parser --help g.parser [-s] [-t] [-n] filename [argument,...]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Print strings for translation</dd> 
<dt><b>-s</b></dt> 
<dd>Write option values to standard output instead of reinvoking script</dd> 
<dt><b>-n</b></dt> 
<dd>Write option values to standard output separated by null character</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>g.parser</i> module provides full parser support for GRASS scripts, including an auto-generated GUI interface, help page template, and command line option checking. In this way a simple script can very quickly be made into a full-fledged GRASS module.</p> <h2>OPTIONS</h2>
<p>Unless the <b>-s</b> or <b>-n</b> switch is used, the arguments are stored in environment variables for use in your scripts. These variables are named &quot;GIS_FLAG_&lt;NAME&gt;&quot; for flags and &quot;GIS_OPT_&lt;NAME&gt;&quot; for options. The names of variables are converted to upper case. For example if an option with key <b>input</b> was defined in the script header, the value will be available in variable <b>GIS_OPT_INPUT</b> and the value of flag with key <b>f</b> will be available in variable <b>GIS_FLAG_F</b>.</p>
<p>For flags, the value will be &quot;1&quot; if the flag was given, and &quot;0&quot; otherwise.</p>
<p>If the <b>-s</b> or <b>-n</b> switch is used, the options and flags are written to standard output in the form <i>opt_&lt;name&gt;=&lt;value&gt;</i> and <i>flag_&lt;name&gt;=&lt;value&gt;</i>, preceded by the string <b>@ARGS_PARSED@</b>. If this string doesn’t appear as the first line of standard output, it indicates that the script was invoked with a switch such as <b>--html-description</b>. In this case, the data written by <i>g.parser</i> to standard output should be copied to the script’s standard output verbatim. If the <b>-s</b> switch is used, the options and flags are separated by newlines. If the <b>-n</b> switch is used, the options and flags are separated by null characters.</p>
<p>Typical header definitions are as follows: <br/>
</p>
<pre># %module
# % description: g.parser test script
# %end
# %flag
# % key: f
# % description: A flag
# %end
# %option
# % key: raster
# % type: string
# % gisprompt: old,cell,raster
# % description: Raster input map
# % required: yes
# %end
</pre><p>With {NULL} it is possible to suppress a predefined description or label.</p><p>The parsers allows using predefined <i>standardized options and</i> <i>flags</i>, see the list of options and flags in the programmer manual. Eg. the option <br/>
</p>
<pre># %option
# % key: raster
# % type: string
# % gisprompt: old,cell,raster
# % description: Raster input map
# % required: yes
# %end
</pre><p>can be easily defined as
</p><pre># %option G_OPT_R_MAP
# % key: raster
# %end
</pre><p>The parser allows defining predefined <i>rules</i> for used options. The syntax of the rules section is following:
</p><pre># %rules
# % exclusive: capfile_output, capfile
# %end
</pre><p>The parser also allows defining &quot;OR&quot; conditions, e.g. requiring raster OR vector (for details, see below), e.g.for options:
</p><pre># %rules
# % required: raster, vector
# %end
</pre><p>and e.g., for flags:
</p><pre># %rules
# % required: -i,-d,-c
# %end
</pre> <h2>NOTES</h2>
<p>An option can be instructed to allow multiple inputs by adding the following line: <br/>
</p>
<pre># % multiple: yes
</pre>
<p>While this will only directly change the <i>Usage</i> section of the help screen, the option’s environmental string may be easily parsed from within a script. For example, individual comma separated identities for an option named &quot;input&quot; can be parsed with the following Bash shell code: <br/>
</p>
<pre>IFS=,
for opt in $GIS_OPT_INPUT ; do
    ... &quot;$opt&quot;
done
</pre>
<p>A &quot;guisection&quot; field may be added to each option and flag to specify that the options should appear in multiple tabs in the auto-generated GUI. Any options without a guisection field go into the &quot;Required&quot; or &quot;Options&quot; tab. For example: <br/>
</p>
<pre># % guisection: tabname
</pre>
<p>would put that option in a tab named <i>tabname</i>.</p>
<p>A &quot;key_desc&quot; field may be added to each option to specify the text that appears in the module’s usage help section. For example: <br/>
</p>
<pre># % key_desc: filename
</pre><p>added to an <b>input</b> option would create the usage summary [input=filename].</p><p>If a script is run with <b>--o</b>, the parser will set GRASS_OVERWRITE=1, which has the same effect as passing <b>--o</b> to every module which is run from the script. Similarly, passing <b>--q</b> or <b>--v</b> will set GRASS_VERBOSE to 0 or 3 respectively, which has the same effect as passing <b>--q</b> or <b>--v</b> to every module which is run from the script. Rather than checking whether <b>--o</b>, <b>--q</b> or <b>--v</b> were used, you should be checking GRASS_OVERWRITE and/or GRASS_VERBOSE instead. If those variables are set, the script should behave the same way regardless of whether they were set by <b>--o</b>, <b>--q</b> or <b>--v</b> being passed to the script or set by other means.</p>
<p>For backwards compatibility reasons, the header definitions can use #% instead of # % as in #% multiple: yes. However, Python code should use # % in order to conform to PEP8.</p> <h2>Conditional parameters</h2>
<p>Marking an option as &quot;required&quot; will result in the parser raising a fatal error if the option is not given, with one exception: if a flag has the suppress_required option, and that flag is given, all requirements are ignored. This feature is intended for flags which abandon &quot;normal operation&quot; for the module; e.g. <i>r.in.gdal</i>’s <b>-f</b> flag (list supported formats) uses it. <br/> But in general, an option cannot be marked as required if it is optional except for the special case of a suppress_required flag. The parser has the ability to specify option relationships.</p>
<p>For C, the relevant functions are those in lib/gis/parser_dependencies.c.</p>
<p>For scripts, relationships are specified using a &quot;rules&quot; section, e.g. <br/>
</p>
<pre># %rules
# % required: altitude,elevation
# %end
</pre><p>specifies that at least one of those options must be given. Both options and flags can be specified (a leading &quot;<b>-</b>&quot; denotes a flag). The available rule types are:</p><ul> <li>exclusive: at most one of the options may be given</li> <li>required: at least one of the options must be given</li> <li>requires: if the first option is given, at least one of the subsequent options must also be given</li> <li>requires_all: if the first option is given, all of the subsequent options must also be given</li> <li>excludes: if the first option is given, none of the subsequent options may be given</li> <li>collective: all or nothing; if any option is given, all must be given</li>
</ul> <h2>AUTOMATED SCRIPT CREATION</h2>
<p>The flag <b>--script</b> added to a GRASS command, generates shell output. To write out a <i>g.parser</i> boilerplate for easy prototyping of Python scripts, the flag <b>--script</b> can be added to any GRASS command. Example: <br/>
</p>
<pre>v.in.db --script
</pre> <h2>Help page template (HTML)</h2>
<p>The flag <b>--html-description</b> added to a GRASS command generates a related help page template in HTML. Example: <br/>
</p>
<pre>v.in.db --html-description
</pre> <h2>GUI window parser (XML)</h2>
<p>The flag <b>--interface-description</b> added to a GRASS command generates a related help page template in XML. Example: <br/>
</p>
<pre>v.in.db --interface-description
</pre> <h2>JSON</h2>
<p>The flag <b>--json</b> added to a GRASS command with parameters mandatorily to be specified generates a module interface description in JSON. Example: <br/>
</p>
<pre>v.in.db driver=sqlite database=mysqlite.db table=pointsfile x=x y=y z=z key=idcol out=dtmpoints --json
{
  &quot;module&quot;: &quot;v.in.db&quot;,
  &quot;id&quot;: &quot;v.in.db_1804289383&quot;,
  &quot;inputs&quot;:[
     {&quot;param&quot;: &quot;table&quot;, &quot;value&quot;: &quot;pointsfile&quot;},
     {&quot;param&quot;: &quot;driver&quot;, &quot;value&quot;: &quot;sqlite&quot;},
     {&quot;param&quot;: &quot;database&quot;, &quot;value&quot;: &quot;mysqlite.db&quot;},
     {&quot;param&quot;: &quot;x&quot;, &quot;value&quot;: &quot;x&quot;},
     {&quot;param&quot;: &quot;y&quot;, &quot;value&quot;: &quot;y&quot;},
     {&quot;param&quot;: &quot;z&quot;, &quot;value&quot;: &quot;z&quot;},
     {&quot;param&quot;: &quot;key&quot;, &quot;value&quot;: &quot;idcol&quot;}
   ],
  &quot;outputs&quot;:[
     {&quot;param&quot;: &quot;output&quot;, &quot;value&quot;: &quot;dtmpoints&quot;}
   ]
}
</pre> <h2>Web Processing Service (WPS)</h2>
<p>The flag <b>--wps-process-description</b> added to a GRASS command generates a Web Processing Service process description. Example: <br/>
</p>
<pre>v.in.db --wps-process-description
</pre> <h2>reStructuredText</h2>
<p>The flag <b>--rst-description</b> added to a GRASS command generates module interface description in reStructuredText, a lightweight markup language. Example: <br/>
</p>
<pre>v.in.db --rst-description
</pre>
<p>reStructuredText is sometimes abbreviated as reST, ReST, or RST. The commonly used file extension is .rst. Don’t be confused with Representational State Transfer (REST) technology.</p> <h2>TRANSLATION</h2>
<p><i>g.parser</i> provides some support for translating the options of scripts. If called with the -t switch before the script filename like this <br/>
</p>
<pre>g.parser -t somescriptfile
</pre>
<p><i>g.parser</i> will print the text of the translatable options to standard output, one per line, and exit. This is for internal use within the build system to prepare GRASS scripts for translation.</p> <h2>EXAMPLES</h2>
<p>All examples below autogenerate the graphical user interface when invoked without parameters of flags:</p>
<p>To run properly, the script needs to be copied into a directory listed in $GRASS_ADDON_PATH environmental variable with the executable flag being set.</p>
<p>The script will provide a GUI (as above) and the following usage help text: <br/>
</p>
<pre>test.py|sh|pl --help
Description:
 g.parser test script (python)
Usage:
 test.sh [-f] raster=string vector=string [option1=string]
   [--verbose] [--quiet]
Flags:
  -f   A flag
 --v   Verbose module output
 --q   Quiet module output
Parameters:
   raster   Raster input map
   vector   Vector input map
  option1   An option
</pre> <h3>Example code for Python</h3>
<pre>#!/usr/bin/env python3
# g.parser demo script for python programming
# %module
# % description: g.parser test script (python)
# % keyword: keyword1
# % keyword: keyword2
# %end
# %flag
# % key: f
# % description: A flag
# %end
# %option G_OPT_R_MAP
# % key: raster
# % required: yes
# %end
# %option G_OPT_V_MAP
# % key: vector
# %end
# %option
# % key: option1
# % type: string
# % description: An option
# % required: no
# %end
import os
import sys
import grass.script as gs
def main():
    flag_f = flags[’f’]
    option1 = options[’option1’]
    raster = options[’raster’]
    vector = options[’vector’]
    #### add your code here ####
    if flag_f:
        print &quot;Flag -f set&quot;
    else:
        print &quot;Flag -f not set&quot;
    # test if parameter present:
    if option1:
        print &quot;Value of option1 option: ’%s’&quot; % option1
    print &quot;Value of raster option: ’%s’&quot; % raster
    print &quot;Value of vector option: ’%s’&quot; % vector
    #### end of your code ####
    return 0
if __name__ == &quot;__main__&quot;:
    options, flags = gs.parser()
    sys.exit(main())
</pre> <h3>Example code for SHELL</h3>
<pre>#!/bin/sh
# g.parser demo script for shell programming
# %module
# % description: g.parser test script (shell)
# %end
# %flag
# % key: f
# % description: A flag
# %end
# %option G_OPT_R_MAP
# % key: raster
# % required: yes
# %end
# %option G_OPT_V_MAP
# % key: vector
# %end
# %option
# % key: option1
# % type: string
# % description: An option
# % required: no
# %end
if [ -z &quot;$GISBASE&quot; ] ; then
    echo &quot;You must be in GRASS to run this program.&quot; 1&gt;&amp;2
    exit 1
fi
if [ &quot;$1&quot; != &quot;@ARGS_PARSED@&quot; ] ; then
    exec g.parser &quot;$0&quot; &quot;$@&quot;
fi
#### add your code below ####
echo &quot;&quot;
if [ $GIS_FLAG_F -eq 1 ] ; then
  g.message message=&quot;Flag -f set&quot;
else
  g.message message=&quot;Flag -f not set&quot;
fi
# test if parameter present:
if [ -n &quot;$GIS_OPT_OPTION1&quot; ] ; then
    echo &quot;Value of GIS_OPT_OPTION1: ’$GIS_OPT_OPTION1’&quot;
fi
g.message message=&quot;Value of GIS_OPT_option1: ’$GIS_OPT_option1’&quot;
g.message message=&quot;Value of GIS_OPT_raster: ’$GIS_OPT_raster’&quot;
g.message message=&quot;Value of GIS_OPT_vect: ’$GIS_OPT_vector’&quot;
#### end of your code ####
</pre> <h3>Example code for Perl</h3>
<pre>#!/usr/bin/perl -w
use strict;
# g.parser demo script
# %module
# %  description: g.parser test script (perl)
# %  keyword: keyword1
# %  keyword: keyword2
# %end
# %flag
# %  key: f
# %  description: A flag
# %end
# %option G_OPT_R_MAP
# % key: raster
# % required: yes
# %end
# %option G_OPT_V_MAP
# % key: vector
# %end
# %option
# % key: option1
# % type: string
# % description: An option
# % required: no
# %end
if ( !$ENV{’GISBASE’} ) {
    printf(STDERR  &quot;You must be in GRASS to run this program.\n&quot;);
    exit 1;
}
if( $ARGV[0] ne ’@ARGS_PARSED@’ ){
    my $arg = &quot;&quot;;
    for (my $i=0; $i &lt; @ARGV;$i++) {
        $arg .= &quot; $ARGV[$i] &quot;;
    }
    system(&quot;$ENV{GISBASE}/bin/g.parser $0 $arg&quot;);
    exit;
}
#### add your code here ####
print  &quot;\n&quot;;
if ( $ENV{’GIS_FLAG_F’} eq &quot;1&quot; ){
   print &quot;Flag -f set\n&quot;
}
else {
   print &quot;Flag -f not set\n&quot;
}
printf (&quot;Value of GIS_OPT_option1: ’%s’\n&quot;, $ENV{’GIS_OPT_OPTION1’});
printf (&quot;Value of GIS_OPT_raster: ’%s’\n&quot;, $ENV{’GIS_OPT_RASTER’});
printf (&quot;Value of GIS_OPT_vect: ’%s’\n&quot;, $ENV{’GIS_OPT_VECTOR’});
#### end of your code ####
</pre> <h3>Easy creation of a script</h3>
<p>By using the <b>--script</b> flag with any GRASS module (must be run in a GRASS session) header, description, keywords, parameters, flags and a template main Python script section will be printed in the terminal which can be saved to a file and used for further script programming.</p>
<p>In this example, the module <i>v.what.rast</i> is used as an example. The output is shown below: <br/>
</p>
<pre>v.what.rast --script
#!/usr/bin/env python3
############################################################################
#
# MODULE:       v.what.rast_wrapper
# AUTHOR(S):    username
# PURPOSE:      Wrapper for v.what.rast
# COPYRIGHT:    (C) 2017 by username, and the GRASS Development Team
#
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
############################################################################
# %module
# % description: Uploads raster values at positions of vector points to the table.
# % keyword: vector, sampling, raster, position, querying, attribute table, surface information
# %end
# %flag
# % key: i
# % description: Interpolate values from the nearest four cells
# %end
# %flag
# % key: p
# % description: Print categories and values instead of updating the database
# %end
# %option
# % key: map
# % type: string
# % required: yes
# % multiple: no
# % key_desc: name
# % label: Name of vector points map for which to edit attributes
# % description: Or data source for direct OGR access
# % gisprompt: old,vector,vector
# %end
# %option
# % key: layer
# % type: string
# % required: no
# % multiple: no
# % label: Layer number or name
# % description: Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.
# % answer: 1
# % gisprompt: old,layer,layer
# %end
# %option
# % key: type
# % type: string
# % required: no
# % multiple: yes
# % options: point,centroid
# % description: Input feature type
# % answer: point
# %end
# %option
# % key: raster
# % type: string
# % required: yes
# % multiple: no
# % key_desc: name
# % description: Name of existing raster map to be queried
# % gisprompt: old,cell,raster
# %end
# %option
# % key: column
# % type: string
# % required: no
# % multiple: no
# % key_desc: name
# % description: Name of attribute column to be updated with the query result
# % gisprompt: old,dbcolumn,dbcolumn
# %end
# %option
# % key: where
# % type: string
# % required: no
# % multiple: no
# % key_desc: sql_query
# % label: WHERE conditions of SQL statement without ’where’ keyword
# % description: Example: income &lt; 1000 and population &gt;= 10000
# %end
import sys
import grass.script as gs
def main():
    # put code here
    return 0
if __name__ == &quot;__main__&quot;:
    options, flags = gs.parser()
    sys.exit(main())
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.filename,</i> <i>g.findfile,</i> <i>g.tempfile</i> <i></i></p>
<p>Overview table: Parser standard options</p>
<p>Style Guide: Developing Python scripts</p>
<p>Related Wiki pages: Using GRASS with other programming languages</p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: g.parser source code (history)</p>
<p>Latest change: Saturday Feb 14 00:16:26 2026 in commit: ae1ae67e52b94c5cef185fac50aa33b38a56875f</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
