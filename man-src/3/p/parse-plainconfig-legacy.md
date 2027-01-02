---
title: "Parse::PlainConfig::Legacy(3)"
name: "parse-plainconfig-legacy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-plainconfig-legacy/"
description: "Parse::PlainConfig::Legacy – Parsing engine Legacy for Parse::PlainConfig"
---

<p>Parse::PlainConfig::Legacy – Parsing engine Legacy for Parse::PlainConfig</p> <h2>VERSION</h2>
<p>$Id: lib/Parse/PlainConfig/Legacy.pm, 3.07 2024/01/10 13:32:06 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Parse::PlainConfig::Legacy;
  $conf = new Parse::PlainConfig::Legacy;
  $conf = Parse::PlainConfig-&gt;new(
    'PARAM_DELIM' =&gt; '=',
    'FILE'        =&gt; '.myrc',
    'MAX_BYTES'   =&gt; 65536,
    'SMART_PARSER =&gt; 1,
    );
  $conf-&gt;property(PARAM_DELIM =&gt; '=');
  $rv = $conf-&gt;read('myconf.conf');
  $rv = $conf-&gt;read;
  $rv = $conf-&gt;readIfNewer;
  $conf-&gt;write('.myrc', 2);
  $conf-&gt;purge;
  @parameters = $conf-&gt;parameters;
  $conf-&gt;parameter(FOO =&gt; "bar");
  $value = $conf-&gt;parameter(FOO);
  $conf-&gt;describe(FOO =&gt; 'This is foo');
  $conf-&gt;coerce("string", qw(FOO BAR));
  @order = $conf-&gt;order;
  $conf-&gt;order(@new_order);
  $errstr = Parse::PlainConfig::Parse::PlainConfig::Legacy::ERROR;
  $rv = $conf-&gt;hasParameter('FOO');</code></pre><h2>DESCRIPTION</h2>
<p>Parse::PlainConfig::Legacy provides OO objects which can parse and generate human-readable configuration files.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>  $conf = new Parse::PlainConfig;
  $conf = Parse::PlainConfig-&gt;new(
    'PARAM_DELIM' =&gt; '=',
    'FILE'        =&gt; '.myrc',
    'MAX_BYTES'   =&gt; 65536,
    'SMART_PARSER =&gt; 1,
    );
</pre>
<p>The object constructor can be called with or without arguments. Arguments available for use include:</p>

<pre>  Argument        Default    Purpose
  =============================================================
  ORDER           []         Specifies specific order of
                             fields to be used while writing
  FILE            undef      Filename for read/write ops
  PARAM_DELIM       ':'        Field/value delimiter
  LIST_DELIM      ','        List delimiter within field values
  HASH_DELIM      '=&gt;'       Hash key/value delimiter within
                             field values
  AUTOPURGE       0          Autopurge enabled/disabled
  COERCE          {}         Field coercion hash
  DEFAULTS        {}         Default field values
  SMART_PARSER    0          Smart parser enabled/disabled
  MAX_BYTES       16384      Integer denoting maximum bytes
                             to read in any given file
  DEFAULTS        {}         Specifies default values for config
                             parameters if not specified/parsed
</pre>
<p><b>COERCE</b> is a hash of field name/data type pairs. If a field is listed in this hash then their values will always be returned in the requested format of either string, list, or hash. Any field coerced to string, for instance, will ignore list and hash delimiters and assume the entire value will always be string value.</p>
<p><b>DEFAULTS</b> is a hash of field name/value pairs. This ensures that even if a field is not explicitly set (either in a conf file or programmatically) a default value can still be retrieved.</p>
<p><b>SMART_PARSER</b> removes the need to backslash end-of-lines to continue the value onto the next. If the following line is indented further than the tag was it will automatically assume that the next line is a continuation of the previous. It also affects the need to encapsulate coerced datatypes with quotation marks for irrelevant delimiters.</p>
<p><b>AUTOPURGE</b> erases all stored parameters and values and applies the defaults (if any) before reading a file. This does not, however, erase any values set for <b>ORDER</b>.</p> <h3>property</h3>
<pre>  $conf-&gt;property(PARAM_DELIM =&gt; '=');
</pre>
<p>This method sets or retrieves the specified property. Please note that this <b>overwrites</b> the current value, even for those properties that are references to lists and hashes.</p>
<p>If you're using this to set a property it will return a boolean true or false depending on the success of the operation. If you're just retrieving a property it will return the value of the property. If you ask for a nonexistent property it will <b>croak</b>.</p>
<p><b>NOTE:</b> As of version 2.07 all hashes and lists are copied both in and out of the object, so any alterations to a referenced structure retrieved will have no effect on the property within the object.</p> <h3>purge</h3>
<pre>  $conf-&gt;purge;
</pre>
<p>This method performs an immediate manual purge. Auto-purge mode clears the configuration hash each time a configuration file is read, so that the internal configuration data consists solely of what is in that file. If you wanted to combine the settings of multiple files that each may exclusively hold some directives, setting this to 'off' will load the combined configuration as you read each file.</p>
<p>You can still clobber configuration values, of course, if the same directive is defined in multiple files. In that case, the last file's value will be the one stored in the hash.</p>
<p>This does not clear the <b>order</b> or <b>coerce</b> properties.</p>
<p>Autopurge mode is disabled by default.</p> <h3>read</h3>
<pre>  $rv = $conf-&gt;read('myconf.conf');
  $rv = $conf-&gt;read;
</pre>
<p>The read method is called initially with a filename as the only argument. This causes the parser to read the file and extract all of the configuration directives from it.</p>
<p>You'll notice that you can also call the read method without an argument. The name of the file read is stored internally, and if already set to a valid value (either by a previous call to <b>read</b> with a filename argument or by setting the <b>FILE</b> property) this will read that file's contents.</p>
<p>The return value will be one if the file was successfully read and parsed, or zero otherwise. The reason for failure can be read via <b>Parse::PlainConfig::Parse::PlainConfig::Legacy::ERROR</b>.</p>
<p>This function will cause the program to croak if called without a filename ever being defined.</p> <h3>readIfNewer</h3>
<pre>  $rv = $conf-&gt;readIfNewer;
</pre>
<p>This method is used to reread &amp; parse the file only if the mtime appears newer than when last read. If the file was successfully reread or appears to be the same it will return true. Any errors will be stored in <b>Parse::PlainConfig::Legacy::ERROR</b> and it will return a false value.</p>
<p>You can determine whether or not the file was read by the true value. If it was re-read it will return 1. If the file appears to be the same age it will return a 2.</p> <h3>write</h3>
<pre>  $conf-&gt;write('.myrc', 2);
</pre>
<p>This method writes the current configuration stored in memory to the specified file, either specified as the first argument, or as stored from an explicit or implicit <b>read</b> call.</p>
<p>The second argument specifies what kind of whitespace padding, if any, to use with the directive/value delimiter. The following values are recognised:</p>

<pre>  Value    Meaning
  ================================================
  0        No padding (i.e., written as KEY:VALUE)
  1        Left padding (i.e., written as KEY :VALUE)
  2        Right padding (i.e., written as KEY: VALUE)
  3        Full padding (i.e., written as KEY : VALUE)
</pre>
<p>Both arguments are optional.</p> <h3>parameters</h3>
<pre>  @parameters = $conf-&gt;parameters;
</pre>
<p>This method returns a list of all the names of the directives currently stored in the configuration hash in no particular order.</p> <h3>parameter</h3>
<pre>  $value = $conf-&gt;parameter('SCALAR1');
  @values = $conf-&gt;parameter('LIST1');
  %values = $conf-&gt;parameter('HASH1');
  $conf-&gt;parameter('SCALAR1', &quot;foo&quot;);
  $conf-&gt;parameter('LIST1', [qw(foo bar)]);
  $conf-&gt;parameter('HASH1', { foo =&gt; 'bar' });
</pre>
<p>This method sets or retrieves the specified parameter. Hash and list values are copied and returned as a list. If the specified parameter is set to be coerced into a specific data type the specified value will be converted to that datatype. This means you can do something like:</p>

<pre>  # SCALAR1 will equal &quot;foo , bar , roo&quot; assuming LIST_DELIM is set to ','
  $conf-&gt;coerce(qw(string SCALAR1));
  $conf-&gt;parameter('SCALAR1', [qw(foo bar roo)]);
  # SCALAR1 will equal &quot;foo =&gt; bar : roo =&gt; ''&quot; assuming HASH_DELIM is set
  # to '=&gt;' and LIST_DELIM is set to ':'
  $conf-&gt;parameter('SCALAR1', { 'foo' =&gt; 'bar', 'roo' =&gt; '' });
</pre>
<p>In order for conversions to be somewhat predictable (in the case of hashes coerced into other values) hash key/value pairs will be assigned to string or list portions according to the alphabetic sort order of the keys.</p> <h3>coerce</h3>
<pre>  $conf-&gt;coerce(&quot;string&quot;, &quot;FOO&quot;, &quot;BAR&quot;);
</pre>
<p>This method configures the parser to coerce values into the specified datatype (either string, list, or hash) and immediately convert any existing values and store them into that datatype as well.</p>
<p><b>NOTE:</b> Coercing existing values into another data type can provide for some interesting conversions. Strings, for instance, are split on the list delimiter when converting to arrays, and similarly on list and hash delimiters for hashes. Going from a hash or list to a string is done in the opposite manner, elements/key-value pairs are joined with the applicable delimiters and concatenated into a string.</p>
<p>For this reason one should try to avoid coercing one data type into another if you can avoid it. Instead one should predefine what the data types for each parameter should be and define that in the COERCE hash passed during object instantiation, or via this method prior to reading and parsing a file.</p> <h3>describe</h3>
<pre>  $conf-&gt;describe(KEY1 =&gt; 'This is foo', KEY2 =&gt; 'This is bar');
</pre>
<p>The describe method takes any number of key/description pairs which will be used as comments preceding the directives in any newly written conf file. You are responsible for prepending a comment character to each line, as well as splitting along your desired text width.</p> <h3>order</h3>
<pre>  @order = $conf-&gt;order;
  $conf-&gt;order(@new_order);
</pre>
<p>This method returns the current order of the configuration directives as read from the file. If called with a list as an argument, it will set the directive order with that list. This method is probably of limited use except when you wish to control the order in which directives are written in new conf files.</p>
<p>Please note that if there are more directives than are present in this list, those extra keys will still be included in the new file, but will appear in alphabetically sorted order at the end, after all of the keys present in the list.</p> <h3>hasParameter</h3>
<pre>  $rv = $conf-&gt;hasParameter('FOO');
</pre>
<p>This function allows you to see if a parameter has been defined or has a default set for it. Returns a boolean value.</p> <h2>DEPRECATED METHODS</h2> <h3>delim</h3>
<pre>  $conf-&gt;delim('=');
</pre>
<p>This method gets and/or sets the parameter name/value delimiter to be used in the conf files. The default delimiter is ':'. This can be multiple characters.</p> <h3>directives</h3>
<pre>  @directives = $conf-&gt;directives;
</pre>
<p>This method returns a list of all the names of the directives currently stored in the configuration hash in no particular order.</p> <h3>get</h3>
<pre>  $field = $conf-&gt;get('KEY1');
  ($field1, $field2) = $conf-&gt;get(qw(KEY1 KEY2));
</pre>
<p>The get method takes any number of directives to retrieve, and returns them. Please note that both hash and list values are passed by reference. In order to protect the internal state information, the contents of either reference is merely a copy of what is in the configuration object's hash. This will <b>not</b> pass you a reference to data stored internally in the object. Because of this, it's perfectly safe for you to shift off values from a list as you process it, and so on.</p> <h3>set</h3>
<pre>  $conf-&gt;set(KEY1 =&gt; 'foo', KEY2 =&gt; 'bar');
</pre>
<p>The set method takes any number of directive/value pairs and copies them into the internal configuration hash.</p> <h3>get_ref</h3>
<pre>  $href = $conf-&gt;get_ref
</pre>
<p><b>Note</b>: This used to give you a reference to the internal configuration hash so you could manipulate it directly. It now only gives you a <b>copy</b> of the internal hash (actually, it's reconstructed has to make it look like the old data structure). In short, any changes you make to this hash <b>will be lost</b>.</p> <h3>error</h3>
<pre>  warn $conf-&gt;error;
</pre>
<p>This method returns a zero-length string if no errors were registered with the last operation, or a text message describing the error.</p> <h3>ERROR</h3>
<pre>  $error = Parse::PlainConfig::ERROR();
</pre>
<p>Lvalue subroutine storing the last error which may have occurred.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Text::ParseWords</dd> 
<dt>o</dt> 
<dd>Text::Tabs</dd>
</dl> <h2>FILE SYNTAX</h2> <h3>TRADITIONAL USAGE</h3>
<p>The plain parser supports the reconstructions of relatively simple data structures. Simple string assignments and one-dimensional arrays and hashes are possible. Below are are various examples of constructs:</p>

<pre>  # Scalar assignment
  FIRST_NAME: Joe
  LAST_NAME: Blow
  # Array assignment
  FAVOURITE_COLOURS: red, yellow, green
  ACCOUNT_NUMBERS:  9956-234-9943211, \
                    2343232-421231445, \
                    004422-03430-0343
  
  # Hash assignment
  CARS:  crown_vic =&gt; 1982, \
         geo       =&gt; 1993
</pre>
<p>As the example above demonstrates, all lines that begin with a '#' (leading whitespace is allowed) are ignored as comments. if '#&quot; occurs in any other position, it is accepted as part of the passed value. This means that you <b>cannot</b> place comments on the same lines as values.</p>
<p>All directives and associated values will have both leading and trailing whitespace stripped from them before being stored in the configuration hash. Whitespace is allowed within both.</p>
<p>In traditional mode (meaning no parameters are set to be coerced into a specific datatype) one must encapsulate list and hash delimiters with quotation marks in order to prevent the string from being split and stored as a list or hash. Quotation marks that are a literal part of the string must be backslashed.</p> <h3>SMART PARSER</h3>
<p>The new parser now provides some options to make the file syntax more convenient. You can activate the smart parser by setting <b>SMART_PARSER</b> to a true value during object instantiation or via the <b>property</b> method.</p>
<p>With the traditional parser you had to backslach the end of all preceding lines if you wanted to split a value into more than one line:</p>

<pre>  FOO:  This line starts here \
        and ends here...
</pre>
<p>With the smart parser enabled that is no longer necessary as long as the following lines are indented further than the first line:</p>

<pre>  FOO:  This line starts here
        and ends here...
</pre>
<p><b>Note:</b> The indentation is compared by byte count with no recognition of tab stops. That means if you indent with spaces on the first line and indent with tabs on the following it may not concantenate those values.</p>
<p>Another benefit of the smart parser is found when you specify a parameter to be of a specific datatype via the <b>COERCE</b> hash during object instantiation or the <b>coerce</b> method. For instance, the traditional parser requires you to encapsulate strings with quotation marks if they contain list or hash delimiters:</p>

<pre>  Quote:  &quot;\&quot;It can't be that easy,\&quot; he said.&quot;
</pre>
<p>Also note how you had to escape quotation marks if they were to be a literal part of the string. With this parameter set to be coerced to a scalar you can simply write:</p>

<pre>  Quote:  &quot;It can't be that easy,&quot; he said.
</pre>
<p>Similarly, you don't have to quote hash delimiters in parameters set to be coerced into lists. Quotation marks as part of an element value must be escaped, though, since unescaped quotation marks are assumed to encapsulate strings containing list delimiters you don't want to split on.</p>
<p><b>Note:</b> The previous versions of Parse::PlainConfig did not allow the user to set keys like:</p>

<pre>  FOO: \
      bar
</pre>
<p>or save empty assignments like</p>

<pre>  FOO:
</pre>
<p>This is no longer the case. Both are now valid and honoured.</p> <h2>SECURITY</h2>
<p><b>WARNING:</b> This parser will attempt to open what ever you pass to it for a filename as is. If this object is to be used in programs that run with permissions other than the calling user, make sure you sanitize any user-supplied filename strings before passing them to this object.</p>
<p>This also uses a blocking b&lt;flock&gt; call to open the file for reading and writing.</p> <h2>DIAGNOSTICS</h2>
<p>Through the use of <b>Paranoid::Debug</b> this module will produce internal diagnostic output to STDERR. It begins logging at log level 7. To enable debugging output please see the pod for Paranoid::Debug.</p>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is licensed under the same terms as Perl, itself. Please see http://dev.perl.org/licenses/ for more information.</p>
<p>(c) 2002 - 2023, Arthur Corliss (corliss@digitalmages.com)</p>
