---
title: "Biber::Config(3)"
name: "biber-config"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-config/"
description: "Biber::Config – Configuration items which need to be saved across the lifetime of a Biber object"
---

<p>Biber::Config – Configuration items which need to be saved across the <br/> lifetime of a Biber object</p>

<pre>  This class contains a static object and static methods to access
  configuration and state data. There are several classes of data in here
  which have separate accessors:
  * Biber options
  * Biblatex options
  * State information used by Biber as it processes entries
  * displaymode date
</pre> <h3>_init</h3>
<pre>    Reset internal hashes to defaults.
</pre> <h3>_initopts</h3>
<pre>    Initialise default options, optionally with config file as argument
</pre> <h3>config_file</h3>
<p>Returns the full path of the <b>Biber</b> configuration file. It returns the first file found among:</p>
<ul> <li>&quot;biber.conf&quot; or &quot;.biber.conf&quot; in the current directory</li> <li>&quot;$HOME/.biber.conf&quot;</li> <li>&quot;$ENV{XDG_CONFIG_HOME}/biber/biber.conf&quot;</li> <li>&quot;$HOME/.config/biber/biber.conf&quot;</li> <li>&quot;$HOME/Library/biber/biber.conf&quot; (Mac OSX only)</li> <li>&quot;$ENV{APPDATA}/biber.conf&quot; (Windows only)</li> <li>the output of &quot;kpsewhich biber.conf&quot; (if available on the system).</li>
</ul>
<p>If no file is found, it returns &quot;undef&quot;.</p> <h3>add_uniq_ignore</h3>
<pre>    Track uniqueness ignore settings found in inheritance data
</pre> <h3>get_uniq_ignore</h3>
<pre>    Retrieve uniqueness ignore settings found in inheritance data
</pre> <h3>postprocess_biber_opts</h3>
<pre>    Place to postprocess biber options when they have been
    gathered from all the possible places that set them
</pre> <h3>set_dm</h3>
<pre>    Sets the data model information object
</pre> <h3>get_dm</h3>
<pre>    Gets the data model information object
</pre> <h3>get_dm_helpers</h3>
<pre>    Sets the datamodel helper lists
</pre> <h3>set_ctrlfile_path</h3>
<pre>    Stores the path to the control file
</pre> <h3>get_ctrlfile_path</h3>
<pre>    Retrieved the path to the control file
</pre> <h3>setoption</h3>
<pre>    Store a Biber config option
</pre> <h3>getoption</h3>
<pre>    Get a Biber option
</pre> <h3>setcmdlineoption</h3>
<pre>    Store a Biber command-line option
</pre> <h3>setconfigfileoption</h3>
<pre>    Store a Biber config-file option
</pre> <h3>iscmdlineoption</h3>
<pre>    Check if an option is explicitly set by user on the command
    line
</pre> <h3>isconfigfileoption</h3>
<pre>    Check if an option is explicitly set by user in their
    config file
</pre> <h3>isexplicitoption</h3>
<pre>    Check if an option is explicitly set by user on the command
    line or in the config file
</pre> <h3>addtoblxoption</h3>
<pre>    Add to an array global biblatex option
</pre> <h3>setblxoption</h3>
<pre>    Set a biblatex option on the appropriate scope
</pre> <h3>getblxoption</h3>
<pre>    Get a biblatex option from the global, per-type or per entry scope
    getblxoption('secnum', 'option', ['entrytype'], ['citekey'])
    Returns the value of option. In order of decreasing preference, returns:
    1. Biblatex option defined for entry
    2. Biblatex option defined for entry type
    3. Biblatex option defined globally
    section number needs to be present only for per-entry options as these might
    differ between sections
</pre> <h3>getblxentryoptions</h3>
<pre>    Get all per-entry options for an entry
</pre> <h3>set_graph</h3>
<pre>   Record node and arc connection types for .dot output
</pre> <h3>get_graph</h3>
<pre>    Return an inheritance graph data structure for an inheritance type
</pre> <h3>set_inheritance</h3>
<pre>    Record that $target inherited information from $source
    Can be used for crossrefs and xdata. This just records that an entry
    inherited from another entry, for loop detection.
</pre> <h3>get_inheritance</h3>
<pre>    Check if $target directly inherited information from $source
    Can be used for crossrefs and xdata
</pre> <h3>is_inheritance_path</h3>
<pre>  Checks for an inheritance path from entry $e1 to $e2
  Can be used for crossrefs and xdata
</pre>
<p>[ <br/> {s =&gt; 'A', <br/> t =&gt; 'B'}, <br/> {s =&gt; 'A', <br/> t =&gt; 'E'}, <br/> {s =&gt; 'B', <br/> t =&gt; 'C'}, <br/> {s =&gt; 'C', <br/> t =&gt; 'D'} ];</p> <h2>keyorder</h2> <h3>set_keyorder</h3>
<pre>  Set key order information
</pre> <h3>set_internal_keyorder</h3>
<pre>  Set key order information for keys with the same order
</pre> <h3>get_keyorder</h3>
<pre>  Get key order information
</pre> <h3>get_internal_keyorder</h3>
<pre>  Get key order information for keys with the same order
</pre> <h3>get_keyorder_max</h3>
<pre>  Get maximum key order number for a section
</pre> <h3>reset_keyorder</h3>
<pre>  Reset keyorder - for use in tests where we switch to allkeys
</pre> <h2>crossrefkeys</h2> <h3>get_crossrefkeys</h3>
<pre>    Return ref to array of keys which are crossref targets
</pre> <h2>xrefkeys</h2> <h3>get_xrefkeys</h3>
<pre>    Return ref to array of keys which are xref targets
</pre> <h3>get_crossrefkey</h3>
<pre>    Return an integer representing the number of times a
    crossref target key has been ref'ed
</pre> <h3>get_xrefkey</h3>
<pre>    Return an integer representing the number of times a
    xref target key has been ref'ed
</pre> <h3>del_crossrefkey</h3>
<pre>    Remove a crossref target key from the crossrefkeys state
</pre> <h3>del_xrefkey</h3>
<pre>    Remove a xref target key from the xrefkeys state
</pre> <h3>incr_crossrefkey</h3>
<pre>    Increment the crossreferences count for a target crossref key
</pre> <h3>incr_xrefkey</h3>
<pre>    Increment the xreferences count for a target xref key
</pre> <h3>dump</h3>
<pre>    Dump config information (for debugging)
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
