---
title: "Config::IniFiles(3)"
name: "config-inifiles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-inifiles/"
description: "Config::IniFiles – A module for reading .ini-style configuration files."
---

<p>Config::IniFiles – A module for reading .ini-style configuration files.</p> <h2>VERSION</h2>
<p>version 3.002000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::IniFiles;
  my $cfg = Config::IniFiles-&gt;new( -file =&gt; "/path/configfile.ini" );
  print "The value is " . $cfg-&gt;val( 'Section', 'Parameter' ) . "."
    if $cfg-&gt;val( 'Section', 'Parameter' );</code></pre><h2>DESCRIPTION</h2>
<p>Config::IniFiles provides a way to have readable configuration files outside your Perl script. Configurations can be imported (inherited, stacked,...), sections can be grouped, and settings can be accessed from a tied hash.</p> <h2>FILE FORMAT</h2>
<p>INI files consist of a number of sections, each preceded with the section name in square brackets, followed by parameter names and their values.</p>

<pre>  [a section]
  Parameter=Value
  [section 2]
  AnotherParameter=Some value
  Setting=Something else
  Parameter=Different scope than the one in the first section
</pre>
<p>The first non-blank character of the line indicating a section must be a left bracket and the last non-blank character of a line indicating a section must be a right bracket. The characters making up the section name can be any symbols at all. However section names must be unique.</p>
<p>Parameters are specified in each section as Name=Value. Any spaces around the equals sign will be ignored, and the value extends to the end of the line (including any whitespace at the end of the line. Parameter names are localized to the namespace of the section, but must be unique within a section.</p>
<p>Both the hash mark (#) and the semicolon (;) are comment characters. by default (this can be changed by configuration). Lines that begin with either of these characters will be ignored. Any amount of whitespace may precede the comment character.</p>
<p>Multi-line or multi-valued parameters may also be defined ala UNIX &quot;here document&quot; syntax:</p>

<pre>  Parameter=&lt;&lt;EOT
  value/line 1
  value/line 2
  EOT
</pre>
<p>You may use any string you want in place of &quot;EOT&quot;. Note that whatever follows the &quot;&lt;&lt;&quot; and what appears at the end of the text MUST match exactly, including any trailing whitespace.</p>
<p>Alternately, as a configuration option (default is off), continuation lines can be allowed:</p>

<pre>  [Section]
  Parameter=this parameter \
    spreads across \
    a few lines
</pre> <h2>USAGE -- Object Interface</h2>
<p>Get a new Config::IniFiles object with the <i>new</i> method:</p>

<pre>  $cfg = Config::IniFiles-&gt;new( -file =&gt; &quot;/path/config_file.ini&quot; );
  $cfg = new Config::IniFiles -file =&gt; &quot;/path/config_file.ini&quot;;
</pre>
<p>Optional named parameters may be specified after the configuration file name. See the <i>new</i> in the <b>METHODS</b> section, below.</p>
<p>Values from the config file are fetched with the val method:</p>

<pre>  $value = $cfg-&gt;val('Section', 'Parameter');
</pre>
<p>If you want a multi-line/value field returned as an array, just specify an array as the receiver:</p>

<pre>  @values = $cfg-&gt;val('Section', 'Parameter');
</pre> <h2>METHODS</h2> <h3>new ( [-option=&gt;value ...] )</h3>
<p>Returns a new configuration object (or &quot;undef&quot; if the configuration file has an error, in which case check the global @Config::IniFiles::errors array for reasons why). One Config::IniFiles object is required per configuration file. The following named parameters are available:</p>
<dl> 
<dt><i>-file</i> filename</dt> 
<dd>Specifies a file to load the parameters from. This 'file' may actually be any of the following things:  <pre>  1) the pathname of a file
    $cfg = Config::IniFiles-&gt;new( -file =&gt; &quot;/path/to/config_file.ini&quot; );
  2) a simple filehandle
    $cfg = Config::IniFiles-&gt;new( -file =&gt; STDIN );
  3) a filehandle glob
    open( CONFIG, &quot;/path/to/config_file.ini&quot; );
    $cfg = Config::IniFiles-&gt;new( -file =&gt; *CONFIG );
  4) a reference to a glob
    open( CONFIG, &quot;/path/to/config_file.ini&quot; );
    $cfg = Config::IniFiles-&gt;new( -file =&gt; \*CONFIG );
  5) an IO::File object
    $io = IO::File-&gt;new( &quot;/path/to/config_file.ini&quot; );
    $cfg = Config::IniFiles-&gt;new( -file =&gt; $io );
  or
    open my $fh, '&lt;', &quot;/path/to/config_file.ini&quot; or die $!;
    $cfg = Config::IniFiles-&gt;new( -file =&gt; $fh );
  6) A reference to a scalar (requires newer versions of IO::Scalar)
    $ini_file_contents = &lt;&lt;EOT
    [section name]
    Parameter=A value
    Setting=Another value
    EOT
    $cfg = Config::IniFiles-&gt;new( -file =&gt; \$ini_file_contents );
    </pre> <p>If this option is not specified, (i.e. you are creating a config file from scratch) you must specify a target file using SetFileName in order to save the parameters.</p> </dd> 
<dt><i>-default</i> section</dt> 
<dd>Specifies a section to be used for default values. For example, in the following configuration file, if you look up the &quot;permissions&quot; parameter in the &quot;joe&quot; section, there is none.  <pre>   [all]
   permissions=Nothing
   [jane]
   name=Jane
   permissions=Open files
   [joe]
   name=Joseph
    </pre> <p>If you create your Config::IniFiles object with a default section of &quot;all&quot; like this:</p>  <pre>   $cfg = Config::IniFiles-&gt;new( -file =&gt; &quot;file.ini&quot;, -default =&gt; &quot;all&quot; );
    </pre> <p>Then requesting a value for a &quot;permissions&quot; in the [joe] section will check for a value from [all] before returning undef.</p>  <pre>   $permissions = $cfg-&gt;val( &quot;joe&quot;, &quot;permissions&quot;);   // returns &quot;Nothing&quot;
    </pre> </dd> 
<dt><i>-fallback</i> section</dt> 
<dd>Specifies a section to be used for parameters outside a section. Default is none. Without -fallback specified (which is the default), reading a configuration file which has a parameter outside a section will fail. With this set to, say, &quot;GENERAL&quot;, this configuration:  <pre>   wrong=wronger
   [joe]
   name=Joseph
    </pre> <p>will be assumed as:</p>  <pre>   [GENERAL]
   wrong=wronger
   [joe]
   name=Joseph
    </pre> <p>Note that Config::IniFiles will also omit the fallback section header when outputting such configuration.</p> </dd> 
<dt><i>-nocase</i> 0|1</dt> 
<dd>Set -nocase =&gt; 1 to handle the config file in a case-insensitive manner (case in values is preserved, however). By default, config files are case-sensitive (i.e., a section named 'Test' is not the same as a section named 'test'). Note that there is an added overhead for turning off case sensitivity.</dd> 
<dt><i>-import</i> object</dt> 
<dd>This allows you to import or inherit existing setting from another Config::IniFiles object. When importing settings from another object, sections with the same name will be merged and parameters that are defined in both the imported object and the <i>-file</i> will take the value of given in the <i>-file</i>. <p>If a <i>-default</i> section is also given on this call, and it does not coincide with the default of the imported object, the new default section will be used instead. If no <i>-default</i> section is given, then the default of the imported object will be used.</p> </dd> 
<dt><i>-allowcontinue</i> 0|1</dt> 
<dd>Set -allowcontinue =&gt; 1 to enable continuation lines in the config file. i.e. if a line ends with a backslash &quot;\&quot;, then the following line is appended to the parameter value, dropping the backslash and the newline character(s). <p>Default behavior is to keep a trailing backslash &quot;\&quot; as a parameter value. Note that continuation cannot be mixed with the &quot;here&quot; value syntax.</p> </dd> 
<dt><i>-allowempty</i> 0|1</dt> 
<dd>If set to 1, then empty files are allowed at ReadConfig time. If set to 0 (the default), an empty configuration file is considered an error.</dd> 
<dt><i>-negativedeltas</i> 0|1</dt> 
<dd>If set to 1 (the default if importing this object from another one), parses and honors lines of the following form in the configuration file:  <pre>  ; [somesection] is deleted
    </pre> <p>or</p>  <pre>  [inthissection]
  ; thisparameter is deleted
    </pre> <p>If set to 0 (the default if not importing), these comments are treated like ordinary ones.</p> <p>The WriteConfig1)&gt; form will output such comments to indicate deleted sections or parameters. This way, reloading a delta file using the same imported object produces the same results in memory again. See &quot; DELTA FEATURES&quot; in IMPORT for more details.</p> </dd> 
<dt><i>-commentchar</i> 'char'</dt> 
<dd>The default comment character is &quot;#&quot;. You may change this by specifying this option to another character. This can be any character except alphanumeric characters, square brackets or the &quot;equal&quot; sign.</dd> 
<dt><i>-allowedcommentchars</i> 'chars'</dt> 
<dd>Allowed default comment characters are &quot;#&quot; and &quot;;&quot;. By specifying this option you may change the range of characters that are used to denote a comment line to include any set of characters <p>Note: that the character specified by <b>-commentchar</b> (see above) is <i>always</i> part of the allowed comment characters.</p> <p>Note 2: The given string is evaluated as a regular expression character class, so '\' must be escaped if you wish to use it.</p> </dd> 
<dt><i>-reloadwarn</i> 0|1</dt> 
<dd>Set -reloadwarn =&gt; 1 to enable a warning message (output to STDERR) whenever the config file is reloaded. The reload message is of the form:  <pre>  PID &lt;PID&gt; reloading config file &lt;file&gt; at YYYY.MM.DD HH:MM:SS
    </pre> <p>Default behavior is to not warn (i.e. -reloadwarn =&gt; 0).</p> <p>This is generally only useful when using Config::IniFiles in a server or daemon application. The application is still responsible for determining when the object is to be reloaded.</p> </dd> 
<dt><i>-nomultiline</i> 0|1</dt> 
<dd>Set -nomultiline =&gt; 1 to output multi-valued parameter as:  <pre> param=value1
 param=value2
    </pre> <p>instead of the default:</p>  <pre> param=&lt;&lt;EOT
 value1
 value2
 EOT
    </pre> <p>As the latter might not be compatible with all applications.</p> </dd> 
<dt><i>-handle_trailing_comment</i> 0|1</dt> 
<dd>Set -handle_trailing_comment =&gt; 1 to enable support of parameter trailing comments. <p>For example, if we have a parameter line like this:</p>  <pre> param1=value1;comment1
    </pre> <p>by default, handle_trailing_comment will be set to <b>0</b>, and we will get <i>value1;comment1</i> as the value of <i>param1</i>. If we have -handle_trailing_comment set to <b>1</b>, then we will get <i>value1</i> as the value for <i>param1</i>, and <i>comment1</i> as the trailing comment of <i>param1</i>.</p> <p>Set and get methods for trailing comments are provided as &quot;SetParameterTrailingComment&quot; and &quot;GetParameterTrailingComment&quot;.</p> </dd> 
<dt><i>-php_compat</i> 0|1</dt> 
<dd>Set -php_compat =&gt; 1 to enable support for PHP like configfiles. <p>The differences between parse_ini_file and Config::IniFiles are:</p>  <pre> # parse_ini_file
 [group]
 val1=&quot;value&quot;
 val2[]=1
 val2[]=2
 vs
 # Config::IniFiles
 [group]
 val1=value
 val2=1
 val2=2
    </pre> <p>This option only affect parsing, not writing new configfiles.</p> <p>Some features from parse_ini_file are not compatible:</p>  <pre> [group]
 val1=&quot;val&quot;'ue'
 val1[key]=1
    </pre> </dd>
</dl> <h3>val ($section, $parameter [, $default] )</h3>
<p>Returns the value of the specified parameter ($parameter) in section $section, returns undef (or $default if specified) if no section or no parameter for the given section exists.</p>
<p>If you want a multi-line/value field returned as an array, just specify an array as the receiver:</p>

<pre>  @values = $cfg-&gt;val('Section', 'Parameter');
</pre>
<p>A multi-line/value field that is returned in a scalar context will be joined using $/ (input record separator, default is \n) if defined, otherwise the values will be joined using \n.</p> <h3>exists($section, $parameter)</h3>
<p>True if and only if there exists a section $section, with a parameter $parameter inside, not counting default values.</p> <h3>push ($section, $parameter, $value, [ $value2, ...])</h3>
<p>Pushes new values at the end of existing value(s) of parameter $parameter in section $section. See below for methods to write the new configuration back out to a file.</p>
<p>You may not set a parameter that didn't exist in the original configuration file. <b>push</b> will return <i>undef</i> if this is attempted. See <b>newval</b> below to do this. Otherwise, it returns 1.</p> <h3>setval ($section, $parameter, $value, [ $value2, ... ])</h3>
<p>Sets the value of parameter $parameter in section $section to $value (or to a set of values). See below for methods to write the new configuration back out to a file.</p>
<p>You may not set a parameter that didn't exist in the original configuration file. <b>setval</b> will return <i>undef</i> if this is attempted. See <b>newval</b> below to do this. Otherwise, it returns 1.</p> <h3>newval($section, $parameter, $value [, $value2, ...])</h3>
<p>Assigns a new value, $value (or set of values) to the parameter $parameter in section $section in the configuration file.</p> <h3>delval($section, $parameter)</h3>
<p>Deletes the specified parameter from the configuration file</p> <h3>ReadConfig</h3>
<p>Forces the configuration file to be re-read. Returns undef if the file can not be opened, no filename was defined (with the &quot;-file&quot; option) when the object was constructed, or an error occurred while reading.</p>
<p>If an error occurs while parsing the INI file the @Config::IniFiles::errors array will contain messages that might help you figure out where the problem is in the file.</p> <h3>Sections</h3>
<p>Returns an array containing section names in the configuration file. If the <i>nocase</i> option was turned on when the config object was created, the section names will be returned in lowercase.</p> <h3>SectionExists ( $sect_name )</h3>
<p>Returns 1 if the specified section exists in the INI file, 0 otherwise (undefined if section_name is not defined).</p> <h3>AddSection ( $sect_name )</h3>
<p>Ensures that the named section exists in the INI file. If the section already exists, nothing is done. In this case, the &quot;new&quot; section will possibly contain data already.</p>
<p>If you really need to have a new section with no parameters in it, check that the name that you're adding isn't in the list of sections already.</p> <h3>DeleteSection ( $sect_name )</h3>
<p>Completely removes the entire section from the configuration.</p> <h3>RenameSection ( $old_section_name, $new_section_name, $include_groupmembers)</h3>
<p>Renames a section if it does not already exist, optionally including groupmembers</p> <h3>CopySection ( $old_section_name, $new_section_name, $include_groupmembers)</h3>
<p>Copies one section to another optionally including groupmembers</p> <h3>Parameters ($sect_name)</h3>
<p>Returns an array containing the parameters contained in the specified section.</p> <h3>Groups</h3>
<p>Returns an array containing the names of available groups.</p>
<p>Groups are specified in the config file as new sections of the form</p>

<pre>  [GroupName MemberName]
</pre>
<p>This is useful for building up lists. Note that parameters within a &quot;member&quot; section are referenced normally (i.e., the section name is still &quot;Groupname Membername&quot;, including the space) - the concept of Groups is to aid people building more complex configuration files.</p> <h3>SetGroupMember ( $sect )</h3>
<p>Makes sure that the specified section is a member of the appropriate group.</p>
<p>Only intended for use in newval.</p> <h3>RemoveGroupMember ( $sect )</h3>
<p>Makes sure that the specified section is no longer a member of the appropriate group. Only intended for use in DeleteSection.</p> <h3>GroupMembers ($group)</h3>
<p>Returns an array containing the members of specified $group. Each element of the array is a section name. For example, given the sections</p>

<pre>  [Group Element 1]
  ...
  [Group Element 2]
  ...
</pre>
<p>GroupMembers would return (&quot;Group Element 1&quot;, &quot;Group Element 2&quot;).</p> <h3>SetWriteMode ($mode)</h3>
<p>Sets the mode (permissions) to use when writing the INI file.</p>
<p>$mode must be a string representation of the octal mode.</p> <h3>GetWriteMode ($mode)</h3>
<p>Gets the current mode (permissions) to use when writing the INI file.</p>
<p>$mode is a string representation of the octal mode.</p> <h3>WriteConfig ($filename [, %options])</h3>
<p>Writes out a new copy of the configuration file. A temporary file is written out and then renamed to the specified filename. Also see <b>BUGS</b> below.</p>
<p>If &quot;-delta&quot; is set to a true value in %options, and this object was imported from another (see &quot;new&quot;), only the differences between this object and the imported one will be recorded. Negative deltas will be encoded into comments, so that a subsequent invocation of <b><i>new()</i></b><i></i> with the same imported object produces the same results (see the <i>-negativedeltas</i> option in &quot;new&quot;).</p>
<p>%options is not required.</p>
<p>Returns true on success, &quot;undef&quot; on failure.</p> <h3>RewriteConfig</h3>
<p>Same as WriteConfig, but specifies that the original configuration file should be rewritten.</p> <h3>GetFileName</h3>
<p>Returns the filename associated with this INI file.</p>
<p>If no filename has been specified, returns undef.</p> <h3>SetFileName ($filename)</h3>
<p>If you created the Config::IniFiles object without initialising from a file, or if you just want to change the name of the file to use for ReadConfig/RewriteConfig from now on, use this method.</p>
<p>Returns $filename if that was a valid name, undef otherwise.</p> <h3>$ini-&gt;OutputConfigToFileHandle($fh, $delta)</h3>
<p>Writes OutputConfig to the $fh filehandle. $delta should be set to 1 1 if writing only delta. This is a newer and safer version of OutputConfig() and one is encouraged to use it instead.</p> <h3>$ini-&gt;OutputConfig($delta)</h3>
<p>Writes OutputConfig to STDOUT. Use <b>select()</b> to redirect STDOUT to the output target before calling this function. Optional argument should be set to 1 if writing only a delta. Also see OutputConfigToFileHandle</p> <h3>SetSectionComment($section, @comment)</h3>
<p>Sets the comment for section $section to the lines contained in @comment.</p>
<p>Each comment line will be prepended with the comment character (default is &quot;#&quot;) if it doesn't already have a comment character (ie: if the line does not start with whitespace followed by an allowed comment character, default is &quot;#&quot; and &quot;;&quot;).</p>
<p>To clear a section comment, use DeleteSectionComment ($section)</p> <h3>GetSectionComment ($section)</h3>
<p>Returns a list of lines, being the comment attached to section $section. In scalar context, returns a string containing the lines of the comment separated by newlines.</p>
<p>The lines are presented as-is, with whatever comment character was originally used on that line.</p> <h3>DeleteSectionComment ($section)</h3>
<p>Removes the comment for the specified section.</p> <h3>SetParameterComment ($section, $parameter, @comment)</h3>
<p>Sets the comment attached to a particular parameter.</p>
<p>Any line of @comment that does not have a comment character will be prepended with one. See &quot;SetSectionComment($section, @comment)&quot; above</p> <h3>GetParameterComment ($section, $parameter)</h3>
<p>Gets the comment attached to a parameter. In list context returns all comments - in scalar context returns them joined by newlines.</p> <h3>DeleteParameterComment ($section, $parameter)</h3>
<p>Deletes the comment attached to a parameter.</p> <h3>GetParameterEOT ($section, $parameter)</h3>
<p>Accessor method for the EOT text (in fact, style) of the specified parameter. If any text is used as an EOT mark, this will be returned. If the parameter was not recorded using HERE style multiple lines, GetParameterEOT returns undef.</p> <h3>$cfg-&gt;SetParameterEOT ($section, $parameter, $EOT)</h3>
<p>Accessor method for the EOT text for the specified parameter. Sets the HERE style marker text to the value $EOT. Once the EOT text is set, that parameter will be saved in HERE style.</p>
<p>To un-set the EOT text, use DeleteParameterEOT ($section, $parameter).</p> <h3>DeleteParameterEOT ($section, $parameter)</h3>
<p>Removes the EOT marker for the given section and parameter. When writing a configuration file, if no EOT marker is defined then &quot;EOT&quot; is used.</p> <h3>SetParameterTrailingComment ($section, $parameter, $cmt)</h3>
<p>Set the end trailing comment for the given section and parameter. If there is a old comment for the parameter, it will be overwritten by the new one.</p>
<p>If there is a new parameter trailing comment to be added, the value should be added first.</p> <h3>GetParameterTrailingComment ($section, $parameter)</h3>
<p>An accessor method to read the trailing comment after the parameter. The trailing comment will be returned if there is one. A null string will be returned if the parameter exists but there is no comment for it. otherwise, undef will be returned.</p> <h3>Delete</h3>
<p>Deletes the entire configuration file in memory.</p> <h2>USAGE -- Tied Hash</h2> <h3>tie %ini, 'Config::IniFiles', (-file=&gt;$filename, [-option=&gt;value ...] )</h3>
<p>Using &quot;tie&quot;, you can tie a hash to a <b>Config::IniFiles</b> object. This creates a new object which you can access through your hash, so you use this instead of the <b>new</b> method. This actually creates a hash of hashes to access the values in the INI file. The options you provide through &quot;tie&quot; are the same as given for the <b>new</b> method, above.</p>
<p>Here's an example:</p>

<pre>  use Config::IniFiles;
  my %ini;
  tie %ini, 'Config::IniFiles', ( -file =&gt; &quot;/path/configfile.ini&quot; );
  print &quot;We have $ini{Section}{Parameter}.&quot; if $ini{Section}{Parameter};
</pre>
<p>Accessing and using the hash works just like accessing a regular hash and many of the object methods are made available through the hash interface.</p>
<p>For those methods that do not coincide with the hash paradigm, you can use the Perl &quot;tied&quot; function to get at the underlying object tied to the hash and call methods on that object. For example, to write the hash out to a new ini file, you would do something like this:</p>

<pre>  tied( %ini )-&gt;WriteConfig( &quot;/newpath/newconfig.ini&quot; ) ||
    die &quot;Could not write settings to new file.&quot;;
</pre> <h3>$val = $ini{$section}{$parameter}</h3>
<p>Returns the value of $parameter in $section.</p>
<p>Multiline values accessed through a hash will be returned as a list in list context and a concatenated value in scalar context.</p> <h3>$ini{$section}{$parameter} = $value;</h3>
<p>Sets the value of $parameter in $section to $value.</p>
<p>To set a multiline or multi-value parameter just assign an array reference to the hash entry, like this:</p>

<pre> $ini{$section}{$parameter} = [$value1, $value2, ...];
</pre>
<p>If the parameter did not exist in the original file, it will be created. However, Perl does not seem to extend autovivification to tied hashes. That means that if you try to say</p>

<pre>  $ini{new_section}{new_paramters} = $val;
</pre>
<p>and the section 'new_section' does not exist, then Perl won't properly create it. In order to work around this you will need to create a hash reference in that section and then assign the parameter value. Something like this should do nicely:</p>

<pre>  $ini{new_section} = {};
  $ini{new_section}{new_paramters} = $val;
</pre> <h3>%hash = %{$ini{$section}}</h3>
<p>Using the tie interface, you can copy whole sections of the ini file into another hash. Note that this makes a copy of the entire section. The new hash in no longer tied to the ini file, In particular, this means -default and -nocase settings will not apply to %hash.</p> <h3>$ini{$section} = {}; %{$ini{$section}} = %parameters;</h3>
<p>Through the hash interface, you have the ability to replace the entire section with a new set of parameters. This call will fail, however, if the argument passed in NOT a hash reference. You must use both lines, as shown above so that Perl recognizes the section as a hash reference context before COPYing over the values from your %parameters hash.</p> <h3>delete $ini{$section}{$parameter}</h3>
<p>When tied to a hash, you can use the Perl &quot;delete&quot; function to completely remove a parameter from a section.</p> <h3>delete $ini{$section}</h3>
<p>The tied interface also allows you to delete an entire section from the ini file using the Perl &quot;delete&quot; function.</p> <h3>%ini = ();</h3>
<p>If you really want to delete <b>all</b> the items in the ini file, this will do it. Of course, the changes won't be written to the actual file unless you call <b>RewriteConfig</b> on the object tied to the hash.</p> <h3>Parameter names</h3>
<dl> 
<dt>my @keys = keys %{$ini{$section}}</dt> 
 
<dt>while (($k, $v) = each %{$ini{$section}}) {...}</dt> 
 
<dt>if( exists %{$ini{$section}}, $parameter ) {...}</dt> 

</dl>
<p>When tied to a hash, you use the Perl &quot;keys&quot; and &quot;each&quot; functions to iteratively list the parameters (&quot;keys&quot;) or parameters and their values (&quot;each&quot;) in a given section.</p>
<p>You can also use the Perl &quot;exists&quot; function to see if a parameter is defined in a given section.</p>
<p>Note that none of these will return parameter names that are part of the default section (if set), although accessing an unknown parameter in the specified section will return a value from the default section if there is one.</p> <h3>Section names</h3>
<dl> 
<dt>foreach( keys %ini ) {...}</dt> 
 
<dt>while (($k, $v) = each %ini) {...}</dt> 
 
<dt>if( exists %ini, $section ) {...}</dt> 

</dl>
<p>When tied to a hash, you use the Perl &quot;keys&quot; and &quot;each&quot; functions to iteratively list the sections in the ini file.</p>
<p>You can also use the Perl &quot;exists&quot; function to see if a section is defined in the file.</p> <h2>IMPORT / DELTA FEATURES</h2>
<p>The <i>-import</i> option to &quot;new&quot; allows one to stack one <i>Config::IniFiles</i> object on top of another (which might be itself stacked in turn and so on recursively, but this is beyond the point). The effect, as briefly explained in &quot;new&quot;, is that the fields appearing in the composite object will be a superposition of those coming from the ``original'' one and the lines coming from the file, the latter taking precedence. For example, let's say that $master and &quot;overlay&quot; were created like this:</p>

<pre>   my $master  = Config::IniFiles-&gt;new(-file =&gt; &quot;master.ini&quot;);
   my $overlay = Config::IniFiles-&gt;new(-file =&gt; &quot;overlay.ini&quot;,
            -import =&gt; $master);
</pre>
<p>If the contents of &quot;master.ini&quot; and &quot;overlay.ini&quot; are respectively</p>

<pre>   ; master.ini
   [section1]
   arg0=unchanged from master.ini
   arg1=val1
   [section2]
   arg2=val2
</pre>
<p>and</p>

<pre>   ; overlay.ini
   [section1]
   arg1=overridden
</pre>
<p>Then &quot;$overlay-&gt;val(&quot;section1&quot;, &quot;arg1&quot;)&quot; is &quot;overridden&quot;, while &quot;$overlay-&gt;val(&quot;section1&quot;, &quot;arg0&quot;)&quot; is &quot;unchanged from master.ini&quot;.</p>
<p>This feature may be used to ship a ``global defaults'' configuration file for a Perl application, that can be overridden piecewise by a much shorter, per-site configuration file. Assuming UNIX-style path names, this would be done like this:</p>

<pre>   my $defaultconfig = Config::IniFiles-&gt;new
       (-file =&gt; &quot;/usr/share/myapp/myapp.ini.default&quot;);
   my $config = Config::IniFiles-&gt;new
       (-file =&gt; &quot;/etc/myapp.ini&quot;, -import =&gt; $defaultconfig);
   # Now use $config and forget about $defaultconfig in the rest of
   # the program
</pre>
<p>Starting with version 2.39, <i>Config::IniFiles</i> also provides features to keep the importing / per-site configuration file small, by only saving those options that were modified by the running program. That is, if one calls</p>

<pre>   $overlay-&gt;setval(&quot;section1&quot;, &quot;arg1&quot;, &quot;anotherval&quot;);
   $overlay-&gt;newval(&quot;section3&quot;, &quot;arg3&quot;, &quot;val3&quot;);
   $overlay-&gt;WriteConfig('overlay.ini', -delta=&gt;1);
</pre>
<p>&quot;overlay.ini&quot; would now contain</p>

<pre>   ; overlay.ini
   [section1]
   arg1=anotherval
   [section3]
   arg3=val3
</pre>
<p>This is called a <i>delta file</i> (see &quot;WriteConfig&quot;). The untouched [section2] and arg0 do not appear, and the config file is therefore shorter; while of course, reloading the configuration into $master and $overlay, either through &quot;$overlay-&gt;ReadConfig()&quot; or through the same code as above (e.g. when application restarts), would yield exactly the same result had the overlay object been saved in whole to the file system.</p>
<p>The only problem with this delta technique is one cannot delete the default values in the overlay configuration file, only change them. This is solved by a file format extension, enabled by the <i>-negativedeltas</i> option to &quot;new&quot;: if, say, one would delete parameters like this,</p>

<pre>   $overlay-&gt;DeleteSection(&quot;section2&quot;);
   $overlay-&gt;delval(&quot;section1&quot;, &quot;arg0&quot;);
   $overlay-&gt;WriteConfig('overlay.ini', -delta=&gt;1);
</pre>
<p>The <i>overlay.ini</i> file would now read:</p>

<pre>   ; overlay.ini
   [section1]
   ; arg0 is deleted
   arg1=anotherval
   ; [section2] is deleted
   [section3]
   arg3=val3
</pre>
<p>Assuming $overlay was later re-read with &quot;-negativedeltas =&gt; 1&quot;, the parser would interpret the deletion comments to yield the correct result, that is, [section2] and arg0 would cease to exist in the $overlay object.</p> <h2>DIAGNOSTICS</h2> <h3>@Config::IniFiles::errors</h3>
<p>Contains a list of errors encountered while parsing the configuration file. If the <i>new</i> method returns <b>undef</b>, check the value of this to find out what's wrong. This value is reset each time a config file is read.</p> <h2>BUGS</h2>
<ul> <li>The output from [Re]WriteConfig/OutputConfig might not be as pretty as it can be. Comments are tied to whatever was immediately below them. And case is not preserved for Section and Parameter names if the -nocase option was used.</li> <li>No locking is done by [Re]WriteConfig. When writing servers, take care that only the parent ever calls this, and consider making your own backup.</li>
</ul> <h2>Data Structure</h2>
<p>Note that this is only a reference for the package maintainers - one of the upcoming revisions to this package will include a total clean up of the data structure.</p>

<pre>  $iniconf-&gt;{cf} = &quot;config_file_name&quot;
          -&gt;{startup_settings} = \%orginal_object_parameters
          -&gt;{imported} = $object WHERE $object-&gt;isa(&quot;Config::IniFiles&quot;)
          -&gt;{nocase} = 0
          -&gt;{reloadwarn} = 0
          -&gt;{sects} = \@sections
          -&gt;{mysects} = \@sections
          -&gt;{sCMT}{$sect} = \@comment_lines
          -&gt;{group}{$group} = \@group_members
          -&gt;{parms}{$sect} = \@section_parms
          -&gt;{myparms}{$sect} = \@section_parms
          -&gt;{EOT}{$sect}{$parm} = &quot;end of text string&quot;
          -&gt;{pCMT}{$sect}{$parm} = \@comment_lines
          -&gt;{v}{$sect}{$parm} = $value   OR  \@values
          -&gt;{e}{$sect} = 1 OR does not exist
          -&gt;{mye}{$sect} = 1 OR does not exists
</pre> <h2>AUTHOR and ACKNOWLEDGEMENTS</h2>
<p>The original code was written by Scott Hutton. Then handled for a time by Rich Bowen (thanks!), and was later managed by Jeremy Wadsack (thanks!), and now is managed by Shlomi Fish ( &lt;http://www.shlomifish.org/&gt; ) with many contributions from various other people.</p>
<p>In particular, special thanks go to (in roughly chronological order):</p>
<p>Bernie Cosell, Alan Young, Alex Satrapa, Mike Blazer, Wilbert van de Pieterman, Steve Campbell, Robert Konigsberg, Scott Dellinger, R. Bernstein, Daniel Winkelmann, Pires Claudio, Adrian Phillips, Marek Rouchal, Luc St Louis, Adam Fischler, Kay Röpke, Matt Wilson, Raviraj Murdeshwar and Slaven Rezic, Florian Pfaff</p>
<p>Geez, that's a lot of people. And apologies to the folks who were missed.</p>
<p>If you want someone to bug about this, that would be:</p>

<pre>    Shlomi Fish &lt;shlomif@cpan.org&gt;
</pre>
<p>If you want more information, or want to participate, go to:</p>
<p>&lt;http://sourceforge.net/projects/config-inifiles/&gt;</p>
<p>Please submit bug reports using the Request Tracker interface at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Config-IniFiles&gt; .</p>
<p>Development discussion occurs on the mailing list config-inifiles-dev@lists.sourceforge.net, which you can subscribe to by going to the project web site (link above).</p> <h2>LICENSE</h2>
<p>This software is copyright (c) 2000 by Scott Hutton and the rest of the Config::IniFiles contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by RBOW and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-Config-IniFiles/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Config::IniFiles
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Config-IniFiles&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Config-IniFiles&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Config-IniFiles&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Config-IniFiles&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Config-IniFiles&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Config::IniFiles&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-config-inifiles at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Config-IniFiles&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-Config-IniFiles&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-Config-IniFiles.git
</pre>
