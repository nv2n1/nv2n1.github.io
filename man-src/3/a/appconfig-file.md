---
title: "AppConfig::File(3)"
name: "appconfig-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig-file/"
description: "AppConfig::File – Perl5 module for reading configuration files."
---

<p>AppConfig::File – Perl5 module for reading configuration files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig::File;
    my $state   = AppConfig::State-&gt;new(\%cfg1);
    my $cfgfile = AppConfig::File-&gt;new($state, $file);
    $cfgfile-&gt;parse($file);            # read config file</code></pre><h2>OVERVIEW</h2>
<p>AppConfig::File is a Perl5 module which reads configuration files and use the contents therein to update variable values in an AppConfig::State object.</p>
<p>AppConfig::File is distributed as part of the AppConfig bundle.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig::File MODULE</h3>
<p>To import and use the AppConfig::File module the following line should appear in your Perl script:</p>

<pre>    use AppConfig::File;
</pre>
<p>AppConfig::File is used automatically if you use the AppConfig module and create an AppConfig::File object through the <b>file()</b> method.</p>
<p>AppConfig::File is implemented using object-oriented methods. A new AppConfig::File object is created and initialised using the AppConfig::File-&gt;<b>new()</b> method. This returns a reference to a new AppConfig::File object. A reference to an AppConfig::State object should be passed in as the first parameter:</p>

<pre>    my $state   = AppConfig::State-&gt;new();
    my $cfgfile = AppConfig::File-&gt;new($state);
</pre>
<p>This will create and return a reference to a new AppConfig::File object.</p> <h3>READING CONFIGURATION FILES</h3>
<p>The parse() method is used to read a configuration file and have the contents update the STATE accordingly.</p>

<pre>    $cfgfile-&gt;parse($file);
</pre>
<p>Multiple files maye be specified and will be read in turn.</p>

<pre>    $cfgfile-&gt;parse($file1, $file2, $file3);
</pre>
<p>The method will return an undef value if it encounters any errors opening the files. It will return immediately without processing any further files. By default, the PEDANTIC option in the AppConfig::State object, $self-&gt;{ STATE }, is turned off and any parsing errors (invalid variables, unvalidated values, etc) will generated warnings, but not cause the method to return. Having processed all files, the method will return 1 if all files were processed without warning or 0 if one or more warnings were raised. When the PEDANTIC option is turned on, the method generates a warning and immediately returns a value of 0 as soon as it encounters any parsing error.</p>
<p>Variables values in the configuration files may be expanded depending on the value of their EXPAND option, as determined from the App::State object. See AppConfig::State for more information on variable expansion.</p> <h3>CONFIGURATION FILE FORMAT</h3>
<p>A configuration file may contain blank lines and comments which are ignored. Comments begin with a '#' as the first character on a line or following one or more whitespace tokens, and continue to the end of the line.</p>

<pre>    # this is a comment
    foo = bar               # so is this
    url = index.html#hello  # this too, but not the '#welcome'
</pre>
<p>Notice how the '#welcome' part of the URL is not treated as a comment because a whitespace character doesn't precede it.</p>
<p>Long lines can be continued onto the next line by ending the first line with a '\'.</p>

<pre>    callsign = alpha bravo camel delta echo foxtrot golf hipowls \
               india juliet kilo llama mike november oscar papa  \
               quebec romeo sierra tango umbrella victor whiskey \
               x-ray yankee zebra
</pre>
<p>Variables that are simple flags and do not expect an argument (ARGCOUNT = ARGCOUNT_NONE) can be specified without any value. They will be set with the value 1, with any value explicitly specified (except &quot;0&quot; and &quot;off&quot;) being ignored. The variable may also be specified with a &quot;no&quot; prefix to implicitly set the variable to 0.</p>

<pre>    verbose                              # on  (1)
    verbose = 1                          # on  (1)
    verbose = 0                          # off (0)
    verbose off                          # off (0)
    verbose on                           # on  (1)
    verbose mumble                       # on  (1)
    noverbose                            # off (0)
</pre>
<p>Variables that expect an argument (ARGCOUNT = ARGCOUNT_ONE) will be set to whatever follows the variable name, up to the end of the current line. An equals sign may be inserted between the variable and value for clarity.</p>

<pre>    room = /home/kitchen     
    room   /home/bedroom
</pre>
<p>Each subsequent re-definition of the variable value overwrites the previous value.</p>

<pre>    print $config-&gt;room();               # prints &quot;/home/bedroom&quot;
</pre>
<p>Variables may be defined to accept multiple values (ARGCOUNT = ARGCOUNT_LIST). Each subsequent definition of the variable adds the value to the list of previously set values for the variable.</p>

<pre>    drink = coffee
    drink = tea
</pre>
<p>A reference to a list of values is returned when the variable is requested.</p>

<pre>    my $beverages = $config-&gt;drinks();
    print join(&quot;, &quot;, @$beverages);      # prints &quot;coffee, tea&quot;
</pre>
<p>Variables may also be defined as hash lists (ARGCOUNT = ARGCOUNT_HASH). Each subsequent definition creates a new key and value in the hash array.</p>

<pre>    alias l=&quot;ls -CF&quot;
    alias h=&quot;history&quot;
</pre>
<p>A reference to the hash is returned when the variable is requested.</p>

<pre>    my $aliases = $config-&gt;alias();
    foreach my $k (keys %$aliases) {
        print &quot;$k =&gt; $aliases-&gt;{ $k }\n&quot;;
    }
</pre>
<p>A large chunk of text can be defined using Perl's &quot;heredoc&quot; quoting style.</p>

<pre>   scalar = &lt;&lt;BOUNDARY_STRING
   line 1
   line 2: Space/linebreaks within a HERE document are kept.
   line 3: The last linebreak (\n) is stripped.
   BOUNDARY_STRING
   hash   key1 = &lt;&lt;'FOO'
     * Quotes (['&quot;]) around the boundary string are simply ignored.
     * Whether the variables in HERE document are expanded depends on
       the EXPAND option of the variable or global setting.
   FOO
   hash = key2 = &lt;&lt;&quot;_bar_&quot;
   Text within HERE document are kept as is.
   # comments are treated as a normal text.
   The same applies to line continuation. \
   _bar_
</pre>
<p>Note that you cannot use HERE document as a key in a hash or a name of a variable.</p>
<p>The '-' prefix can be used to reset a variable to its default value and the '+' prefix can be used to set it to 1</p>

<pre>    -verbose
    +debug
</pre>
<p>Variable, environment variable and tilde (home directory) expansions Variable values may contain references to other AppConfig variables, environment variables and/or users' home directories. These will be expanded depending on the EXPAND value for each variable or the GLOBAL EXPAND value.</p>
<p>Three different expansion types may be applied:</p>

<pre>    bin = ~/bin          # expand '~' to home dir if EXPAND_UID
    tmp = ~abw/tmp       # as above, but home dir for user 'abw'
    perl = $bin/perl     # expand value of 'bin' variable if EXPAND_VAR
    ripl = $(bin)/ripl   # as above with explicit parens
    home = ${HOME}       # expand HOME environment var if EXPAND_ENV
</pre>
<p>See AppConfig::State for more information on expanding variable values.</p>
<p>The configuration files may have variables arranged in blocks. A block header, consisting of the block name in square brackets, introduces a configuration block. The block name and an underscore are then prefixed to the names of all variables subsequently referenced in that block. The block continues until the next block definition or to the end of the current file.</p>

<pre>    [block1]
    foo = 10             # block1_foo = 10
    [block2]
    foo = 20             # block2_foo = 20
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley, &lt;abw@wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>AppConfig, AppConfig::State</p>
