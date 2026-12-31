---

title: "smilint(1)"
name: "smilint"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smilint/"
description: "smilint – syntax and semantic checks of SMIv1/v2 and SPPI modules"
---

<p>smilint – syntax and semantic checks of SMIv1/v2 and SPPI modules</p> <h2>SYNOPSIS</h2>
<pre><code>smilint [ -Vhersm ] [ -c file ] [ -p module ] [ -l level ] [ -i error-pattern ] module(s)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>smilint</b> program is used to check MIB or PIB modules for syntax errors and semantics at some degree. SMIv1/v2 style MIB modules as well as SPPI PIB modules are supported.</p>
<p>The rules that <b>smilint</b> is based on are taken from RFC 1155, RFC 1212 and RFC 1215 for SMIv1, RFCs 2578-2580 for SMIv2, RFC 3159 for SPPI.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Show the smilint version and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-e, --error-list</b></dt> 
<dd>Show a list of all known error messages and exit. Error messages can have associated tags, shown in braces at the end of each line. The tags can be used with the -i option to ignore certain error messages.</dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>Report errors and warnings also for recursively imported modules.</dd> 
<dt><b>-s, --severity</b></dt> 
<dd>Show the error severity in brackets before error messages.</dd> 
<dt><b>-m, --error-names</b></dt> 
<dd>Show the error names in braces before error messages.</dd> 
<dt><b>-c </b><i>file</i><b>, --config=</b><i>file</i><b></b></dt> 
<dd>Read <i>file</i> instead of any other (global and user) configuration file.</dd> 
<dt><b>-p </b><i>module</i><b>, --preload=</b><i>module</i><b></b></dt> 
<dd>Preload the module <i>module</i> before reading the main module(s). This may be helpful if an incomplete main module misses to import some definitions.</dd> 
<dt><b>-l </b><i>level</i><b>, --level=</b><i>level</i><b></b></dt> 
<dd>Report errors and warnings up to the given severity <i>level</i>. See below for a description of the error levels. The default error level is 3.</dd> 
<dt><b>-i </b><i>prefix</i><b>, --ignore=</b><i>prefix</i><b></b></dt> 
<dd>Ignore all errors that have a tag which matches <i>prefix</i>. A list of error tags can be retrieved by calling smilint with the -e option.</dd> 
<dt><i>module(s)</i></dt> 
<dd>These are the modules to be checked. If a module argument represents a path name (identified by containing at least one dot or slash character), this is assumed to be the exact file to read. Otherwise, if a module is identified by its plain module name, it is searched according to libsmi internal rules. See <b>smi_config(3)</b> for more details.</dd>
</dl> <h2>ERROR AND WARNING LEVELS</h2>
<p>All generated error and warning messages have an associated severity level. The actual severity levels are:</p>
<dl> 
<dt>0</dt> 
<dd>Internal error, no recovery possible. Examples are memory allocation failures. Errors of this level usually cause the application to abort.</dd> 
<dt>1</dt> 
<dd>Major SMI/SPPI error, recovery somehow possible but may lead to severe problems. Examples are lexically unexpected characters or unknown keywords. Errors of this kind usually lead to follow-on errors.</dd> 
<dt>2</dt> 
<dd>SMI/SPPI error which is probably tolerated by some implementations. Examples are MIB/PIB modules which mix constructs from different SMI/SPPI versions.</dd> 
<dt>3</dt> 
<dd>SMI/SPPI error which is likely tolerated by many implementations. Examples are misplaced SMIv2 MODULE-IDENTITY invocations or SMIv2 textual conventions derived from other textual conventions.</dd> 
<dt>4</dt> 
<dd>Something which is not strictly an error but which is recommended to be changed. Warnings of this level are usually considered during MIB reviews.</dd> 
<dt>5</dt> 
<dd>Something that is basically correct but might be problematic in certain environments or usage scenarios. Examples are warnings that identifiers only differ in case or that type definitions are not used within the defining module.</dd> 
<dt>6</dt> 
<dd>Messages of this level are auxiliary notices. Examples are messages that point to a previous definition in case of a redefinition.</dd>
</dl>
<p>Higher levels are currently not used and lead to the same effects as level 6 does. Note that errors up to level 3 are errors violating the specifications and must be fixed by the responsible author. The warnings generated with level 4 should be considered during normal MIB/PIB reviews.</p> <h2>EXAMPLE</h2>
<p>This example checks the file RMON2-MIB in the current directory (note that the `./' prefix ensures this). The error level is raised to 6 and warnings that claim about identifier names that exceed a length of 32 characters are suppressed.</p>
<pre>  $ smilint -l 6 -i namelength-32 ./RMON2-MIB
  ./RMON2-MIB:3935: unexpected type restriction
  ./RMON2-MIB:3936: unexpected type restriction
  ./RMON2-MIB:3937: unexpected type restriction
  ./RMON2-MIB:3938: unexpected type restriction
  ./RMON2-MIB:3939: unexpected type restriction
  ./RMON2-MIB:3940: unexpected type restriction
  ./RMON2-MIB:4164: scalar object must not have a `read-create' access value
</pre> <h2>SEE ALSO</h2>
<p>The <b>libsmi</b>(3) project is documented at <b>http://www.ibr.cs.tu-bs.de/projects/libsmi/</b>. Other commonly used MIB checkers are <b>mosy</b>(1) and <b>smicng</b>(1).</p> <h2>AUTHORS</h2>
<p>(C) 1999-2004 F. Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt; <br/> (C) 1999-2002 J. Schoenwaelder, TU Braunschweig, Germany &lt;schoenw@ibr.cs.tu-bs.de&gt; <br/> (C) 2002-2003 J. Schoenwaelder, University of Osnabrueck, Germany <br/> (C) 2003-2004 J. Schoenwaelder, International University Bremen, Germany <br/> (C) 2001-2002 T. Klie, TU Braunschweig, Germany &lt;tklie@ibr.cs.tu-bs.de&gt; <br/> (C) 2002 M. Bunkus, TU Braunschweig, Germany &lt;bunkus@ibr.cs.tu-bs.de&gt; <br/> and contributions by many other people.</p>
