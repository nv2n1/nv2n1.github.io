---
title: "AptPkg::Config(3)"
name: "aptpkg-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-config/"
description: "AptPkg::Config – APT configuration interface"
---

<p>AptPkg::Config – APT configuration interface</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::Config;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::Config module provides an interface to <b>APT</b>'s configuration mechanism.</p>
<p>Provides a configuration file and command line parser for a tree-oriented configuration environment.</p> <h3>AptPkg::Config</h3>
<p>The AptPkg::Config package implements the <b>APT</b> Configuration class.</p>
<p>A global instance of the libapt-pkg _config instance is provided as $AptPkg::Config::_config, and may be imported.</p>
<p>The following methods are implemented:</p>
<dl> 
<dt>get(<i>KEY</i>, [<i>DEFAULT</i>])</dt> 
<dd>Fetch the value of <i>KEY</i> from the configuration object, returning undef if not found (or <i>DEFAULT</i> if given). <p>If the key ends in ::, an array of values is returned in an array context, or a string containing the values separated by spaces in a scalar context.</p> <p>A trailing /f, /d, /b or /i causes file, directory, boolean or integer interpretation (the underlying XS call is FindAny).</p> </dd> 
<dt>get_file(<i>KEY</i>, [<i>DEFAULT</i>]), get_dir(<i>KEY</i>, [<i>DEFAULT</i>])</dt> 
<dd>Variants of get which prepend the directory value from the parent key. The get_dir method additionally appends a `/'. <p>For example, given the configuration file:</p>  <pre>    foo &quot;/some/dir/&quot; { bar &quot;value&quot;; }
    </pre> <p>then:</p>  <pre>    $conf-&gt;get(&quot;foo::bar&quot;)      # &quot;value&quot;
    $conf-&gt;get_file(&quot;foo::bar&quot;) # &quot;/some/dir/value&quot;
    $conf-&gt;get_dir(&quot;foo::bar&quot;)  # &quot;/some/dir/value/&quot;
    </pre> </dd> 
<dt>get_bool(<i>KEY</i>, [<i>DEFAULT</i>])</dt> 
<dd>Another get variant, which returns true (1) if the value contains any of:  <pre>    1 yes true with on enable
    </pre> <p>otherwise false ('').</p> </dd> 
<dt>set(<i>KEY</i>, <i>VALUE</i>)</dt> 
<dd>Set configuration entry <i>KEY</i> to <i>VALUE</i>. Returns <i>VALUE</i>. Note that empty parent entries may be created for <i>KEY</i>s containing ::.</dd> 
<dt>exists(<i>KEY</i>)</dt> 
<dd>Test if <i>KEY</i> exists in the configuration.</dd> 
<dt>dump</dt> 
<dd>Principally for debugging, output the contents of the configuration object to stderr.</dd> 
<dt>read_file(<i>FILE</i>, [<i>AS_SECTIONAL</i>, [<i>DEPTH</i>]])</dt> 
<dd>Load the contents of <i>FILE</i> into the object. The format of the file is described in <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5). <p>If the <i>AS_SECTIONAL</i> argument is true, then the file is parsed as a BIND-style config. That is:</p>  <pre>    foo &quot;bar&quot; { baz &quot;quux&quot;; }
    </pre> <p>is interpreted as if it were:</p>  <pre>    foo::bar { baz &quot;quux&quot;; }
    </pre> <p>The <i>DEPTH</i> argument may be used to restrict the number of nested include directives processed.</p> </dd> 
<dt>read_dir(<i>DIR</i>, [<i>AS_SECTIONAL</i>, [<i>DEPTH</i>]])</dt> 
<dd>Load configuration from all files in <i>DIR</i>.</dd> 
<dt>init</dt> 
<dd>Initialise the configuration object with some default values for the libapt-pkg library and reads the default configuration file /etc/apt/apt.conf (or as given by the environment variable APT_CONFIG) if it exists.</dd> 
<dt>system</dt> 
<dd>Return the AptPkg::System object appropriate for this system.</dd> 
<dt>parse_cmdline(<i>DEFS</i>, [<i>ARG</i>, ...])</dt> 
<dd>Parse the arguments given by <i>ARG</i>s based on the contents of <i>DEFS</i> and returns the list of remaining arguments. <p>Note, the function does not return if there are errors processing the args. Use eval to trap such errors.</p> <p><i>DEFS</i> is a reference to an array containing a set argument definition arrays. The elements of each definition define: the short argument character, the long argument string, the configuration key and the optional argument type (defaults to Boolean).</p> <p>Valid argument types are defined by the strings:</p>  <pre>    HasArg      takes an argument value (-f foo)
    IntLevel    defines an integer value (-q -q, -qq, -q2, -q=2)
    Boolean     true/false (-d, -d=true, -d=yes, --no-d, -d=false, etc)
    InvBoolean  same as Boolean but false with no specified sense (-d)
    ConfigFile  load the specified configuration file
    ArbItem     arbitrary configuration string of the form key=value
    </pre> <p>The configuration key in the last two cases is ignored, and for the rest gives the key into which the value is placed.</p> <p>Single case equivalents also work (has_arg == HasArg).</p> <p>Example:</p>  <pre>    @files = $conf-&gt;parse_cmndline([
            [ 'h', 'help', 'help' ],
            [ 'v', 'version', 'version' ],
            [ 'c', 'config-file', '', ConfigFile ],
            [ 'o', 'option', '', ArbItem ],
        ], @ARGV);
    </pre> </dd>
</dl>
<p>The module uses AptPkg::hash to provide a hash-like access to the object, so that $conf-&gt;{key} is equivalent to using the get/set methods.</p>
<p>Additionally inherits the constructor (new) and keys methods from that module.</p>
<p>Methods of the internal XS object (AptPkg::_config) such as Find may also be used. See AptPkg.</p> <h3>AptPkg::Config::Iter</h3>
<p>Iterator object for AptPkg::Config which is returned by the keys method.</p>
<dl> 
<dt>new(<i>XS_OBJ</i>, [<i>ROOT</i>])</dt> 
<dd>Constructor, which is invoked by the keys method. <i>ROOT</i>, if given determines the subset of the tree to walk (may be given as an argument to keys).</dd> 
<dt>next</dt> 
<dd>Returns the current key and advances to the next.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>AptPkg::System</b>(3pm), <b>AptPkg</b>(3pm), <b>AptPkg::hash</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
