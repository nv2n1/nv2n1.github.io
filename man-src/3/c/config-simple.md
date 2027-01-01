---
title: "Config::Simple(3)"
name: "config-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-simple/"
description: "Config::Simple – simple configuration file class"
---

<p>Config::Simple – simple configuration file class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Simple;
  # --- Simple usage. Loads the config. file into a hash:
  Config::Simple-&gt;import_from('app.ini', \%Config);
  # --- OO interface:
  $cfg = new Config::Simple('app.ini');
  # accessing values:
  $user = $cfg-&gt;param('User');
  # getting the values as a hash:
  %Config = $cfg-&gt;vars();
  # updating value with a string
  $cfg-&gt;param('User', 'sherzodR');
  # updating a value with an array:
  $cfg-&gt;param('Users', ['sherzodR', 'geek', 'merlyn']);
  # adding a new block to an ini-file:
  $cfg-&gt;param(-block=&gt;'last-access', -values=&gt;{'time'=&gt;time()});
  # accessing a block of an ini-file;
  $mysql = $cfg-&gt;param(-block=&gt;'mysql');
  # saving the changes back to file:
  $cfg-&gt;save();
  # --- tie() interface
  tie %Config, "Config::Simple", 'app.ini';</code></pre><h2>ABSTRACT</h2>
<p>Reading and writing configuration files is one of the most frequent tasks of any software design. Config::Simple is the library that helps you with it.</p>
<p>Config::Simple is a class representing configuration file object. It supports several configuration file syntax and tries to identify the file syntax automatically. Library supports parsing, updating and creating configuration files.</p> <h2>ABOUT CONFIGURATION FILES</h2>
<p>Keeping configurable variables in your program source code is ugly, really. And for people without much of a programming experience, configuring your programs is like performing black magic. Besides, if you need to access these values from within multiple files, want your programs to be able to update configuration files or want to provide a friendlier user interface for your configuration files, you just have to store them in an external file. That's where Config::Simple comes into play, making it very easy to read and write configuration files.</p>
<p>If you have never used configuration files before, here is a brief overview of various syntax to choose from. Otherwise you can jump to &quot;PROGRAMMING STYLE&quot;.</p> <h3>SIMPLE CONFIGURATION FILE</h3>
<p>Simple syntax is what you need for most of your projects. These are, as the name asserts, the simplest. File consists of key/value pairs, delimited by nothing but white space. Keys (variables) should be strictly alpha-numeric with possible dashes (-). Values can hold any arbitrary text. Here is an example of such a configuration file:</p>

<pre>  Alias     /exec
  TempFile  /usr/tmp
</pre>
<p>Comments start with a pound ('#') sign and cannot share the same line with other configuration data.</p> <h3>HTTP-LIKE SYNTAX</h3>
<p>This format of separating key/value pairs is used by HTTP messages. Each key/value is separated by semi-colon (:). Keys are alphanumeric strings with possible '-'. Values can be any arbitrary text:</p>
<p>Example:</p>

<pre>  Alias: /exec
  TempFile: /usr/tmp
</pre>
<p>It is OK to have spaces around ':'. Comments start with '#' and cannot share the same line with other configuration data.</p> <h3>INI-FILE</h3>
<p>These configuration files are more native to Win32 systems. Data is organized in blocks. Each key/value pair is delimited with an equal (=) sign. Blocks are declared on their own lines enclosed in '[' and ']':</p>

<pre>  [BLOCK1]
  KEY1=VALUE1
  KEY2=VALUE2
  [BLOCK2]
  KEY1=VALUE1
  KEY2=VALUE2
</pre>
<p>Your Winamp 2.x play list is an example of such a configuration file.</p>
<p>This is the perfect choice if you need to organize your configuration file into categories:</p>

<pre>  [site]
  url=&quot;http://www.handalak.com&quot;
  title=&quot;Web site of a \&quot;Geek\&quot;&quot;
  author=sherzodr
  [mysql]  
  dsn=&quot;dbi:mysql:db_name;host=handalak.com&quot;
  user=sherzodr
  password=marley01
</pre> <h3>SIMPLIFIED INI-FILE</h3>
<p>These files are pretty much similar to traditional ini-files, except they don't have any block declarations. This style is handy if you do not want any categorization in your configuration file, but still want to use '=' delimited key/value pairs. While working with such files, Config::Simple assigns them to a default block, called 'default' by default :-).</p>

<pre>  url = &quot;http://www.handalak.com&quot;
</pre>
<p>Comments can begin with either pound ('#') or semi-colon (';'). Each comment should reside on its own line</p> <h2>PROGRAMMING STYLE</h2>
<p>Most of the programs simply need to be able to read settings from a configuration file and assign them to a hash. If that's all you need, you can simply use its <b>import_from()</b> - class method with the name of the configuration file and a reference to an existing (possibly empty) hash:</p>

<pre>  Config::Simple-&gt;import_from('myconf.cfg', \%Config);
</pre>
<p>Now your hash %Config holds all the configuration file's key/value pairs. Keys of a hash are variable names inside your configuration file, and values are their respective values. If &quot;myconf.cfg&quot; was a traditional ini-file, keys of the hash consist of block name and variable delimited with a dot, such as &quot;block.var&quot;.</p>
<p>If that's all you need, you can stop right here. Otherwise, read on. There is much more Config::Simple offers.</p> <h3>READING THE CONFIGURATION FILE</h3>
<p>To be able to use more features of the library, you will need to use its object interface:</p>

<pre>  $cfg = new Config::Simple('app.cfg');
</pre>
<p>The above line reads and parses the configuration file accordingly. It tries to guess which syntax is used by passing the file to <b>guess_syntax()</b> method. Alternatively, you can create an empty object, and only then read the configuration file in:</p>

<pre>  $cfg = new Config::Simple();
  $cfg-&gt;read('app.cfg');
</pre>
<p>As in the first example, <b>read()</b> also calls <b>guess_syntax()</b> method on the file.</p>
<p>If, for any reason, it fails to guess the syntax correctly (which is less likely), you can try to debug by using its <b>guess_syntax()</b> method. It expects file handle for a configuration file and returns the name of a syntax. Return value is one of &quot;ini&quot;, &quot;simple&quot; or &quot;http&quot;.</p>

<pre>  open(FH, &quot;app.cfg&quot;);
  printf(&quot;This file uses '%s' syntax\n&quot;, $cfg-&gt;guess_syntax(\*FH));
</pre> <h3>ACCESSING VALUES</h3>
<p>After you read the configuration file in successfully, you can use <b>param()</b> method to access the configuration values. For example:</p>

<pre>  $user = $cfg-&gt;param(&quot;User&quot;);
</pre>
<p>will return the value of &quot;User&quot; from either simple configuration file, or http-styled configuration as well as simplified ini-files. To access the value from a traditional ini-file, consider the following syntax:</p>

<pre>  $user = $cfg-&gt;param(&quot;mysql.user&quot;);
</pre>
<p>The above returns the value of &quot;user&quot; from within &quot;[mysql]&quot; block. Notice the use of dot &quot;.&quot; to delimit block and key names.</p>
<p>Config::Simple also supports <b>vars()</b> method, which, depending on the context used, returns all the values either as hashref or hash:</p>

<pre>  my %Config = $cfg-&gt;vars();
  print &quot;Username: $Config{User}&quot;;
  # If it was a traditional ini-file:
  print &quot;Username: $Config{'mysql.user'}&quot;;
</pre>
<p>If you call <b>vars()</b> in scalar context, you will end up with a reference to a hash:</p>

<pre>  my $Config = $cfg-&gt;vars();
  print &quot;Username: $Config-&gt;{User}&quot;;
</pre>
<p>If you know what you're doing, you can also have an option of importing all the names from the configuration file into your current name space as global variables. All the block/key names will be uppercased and will be converted to Perl's valid variable names; that is, all the dots (block-key separator) and other '\W' characters will be substituted with underscore '_':</p>

<pre>  $cfg = new Config::Simple('app.cfg');
  $cfg-&gt;import_names();
  # or, with a single line:
  Config::Simple-&gt;new('app.cfg')-&gt;import_names();
  
  print STDERR &quot;Debugging mode is on&quot; if $DEBUG_MODE;
</pre>
<p>In the above example, if there was a variable 'mode' under '[debug]' block, it will be now accessible via $DEBUG_MODE, as opposed to $cfg-&gt;param('debug.mode');</p>
<p>import_names() by default imports the values to its caller's name space. Optionally, you can specify where to import the values by passing the name of the name space as the first argument. It also prevents potential name collisions:</p>

<pre>  Config::Simple-&gt;new('app.cfg')-&gt;import_names('CFG');
  print STDERR &quot;Debugging mode is on&quot; if $CFG::DEBUG_MODE;
</pre>
<p>If all you want is to import values from a configuration file, the above syntax may still seem longer than necessary. That's why Config::Simple supports <b>import_from()</b> - class method, which is called with the name of the configuration file. It will call <b>import_names()</b> for you:</p>

<pre>  Config::Simple-&gt;import_from('app.cfg');
</pre>
<p>The above line imports all the variables into the caller's name space. It's similar to calling <b>import_names()</b> on an object. If you pass a string as the second argument, it will treat it as the alternative name space to import the names into. As we already showed in the very first example, you can also pass a reference to an existing hash as the second argument. In this case, that hash will be modified with the values of the configuration file.</p>

<pre>  # import into $CFG name space:
  Config::Simple-&gt;import_from('app.cfg', 'CFG');
  # import into %Config hash:
  Config::Simple-&gt;import_from('app.cfg', \%Config);
</pre>
<p>The above line imports all the values to 'CFG' name space. <b>import_from()</b> returns underlying Config::Simple object (which you may not even need anymore):</p>

<pre>  $cfg = Config::Simple-&gt;import_from('app.cfg', \my %Config);
  $cfg-&gt;write('app.cfg.bak');
</pre> <h3>UPDATING THE VALUES</h3>
<p>Configuration values, once read into Config::Simple, can be updated from within your program by using the same <b>param()</b> method used for accessing them. For example:</p>

<pre>  $cfg-&gt;param(&quot;User&quot;, &quot;sherzodR&quot;);
</pre>
<p>The above line changes the value of &quot;User&quot; to &quot;sherzodR&quot;. Similar syntax is applicable for ini-files as well:</p>

<pre>  $cfg-&gt;param(&quot;mysql.user&quot;, &quot;sherzodR&quot;);
</pre>
<p>If the key you're trying to update does not exist, it will be created. For example, to add a new &quot;[session]&quot; block to your ini-file, assuming this block doesn't already exist:</p>

<pre>  $cfg-&gt;param(&quot;session.life&quot;, &quot;+1M&quot;);
</pre>
<p>You can also delete values calling <b>delete()</b> method with the name of the variable:</p>

<pre>  $cfg-&gt;delete('mysql.user'); # deletes 'user' under [mysql] block
</pre> <h3>SAVING/WRITING CONFIGURATION FILES</h3>
<p>The above updates to the configuration values are in-memory operations. They do not reflect in the file itself. To modify the files accordingly, you need to call either &quot;<b>write()</b>&quot; or &quot;<b>save()</b>&quot; methods on the object:</p>

<pre>  $cfg-&gt;write();
</pre>
<p>The above line writes the modifications to the configuration file. Alternatively, you can pass a name to either <b>write()</b> or <b>save()</b> to indicate the name of the file to create instead of modifying existing configuration file:</p>

<pre>  $cfg-&gt;write(&quot;app.cfg.bak&quot;);
</pre>
<p>If you want the changes saved at all times, you can turn &quot;autosave&quot; mode on by passing true value to $cfg-&gt;<b>autosave()</b>. It will make sure before your program is terminated, all the configuration values are written back to its file:</p>

<pre>  $cfg = new Config::Simple('aff.cfg');
  $cfg-&gt;autosave(1);
</pre> <h3>CREATING CONFIGURATION FILES</h3>
<p>Occasionally, your programs may want to create their own configuration files on the fly, possibly from a user input. To create a configuration file from scratch using Config::Simple, simply create an empty configuration file object and define your syntax. You can do it by either passing &quot;syntax&quot; option to <b>new()</b>, or by calling <b>syntax()</b> method. Then play with <b>param()</b> method as you normally would. When you're done, call <b>write()</b> method with the name of the configuration file:</p>

<pre>  $cfg = new Config::Simple(syntax=&gt;'ini');
  # or you could also do:
  # $cfg-&gt;autosave('ini')
  $cfg-&gt;param(&quot;mysql.dsn&quot;, &quot;DBI:mysql:db;host=handalak.com&quot;);
  $cfg-&gt;param(&quot;mysql.user&quot;, &quot;sherzodr&quot;);
  $cfg-&gt;param(&quot;mysql.pass&quot;, 'marley01');
  $cfg-&gt;param(&quot;site.title&quot;, 'sherzodR &quot;The Geek&quot;');
  $cfg-&gt;write(&quot;new.cfg&quot;);
</pre>
<p>This creates a file &quot;new.cfg&quot; with the following content:</p>

<pre>  ; Config::Simple 4.43
  ; Sat Mar  8 00:32:49 2003
  [site]
  title=sherzodR &quot;The Geek&quot;
  [mysql]
  pass=marley01
  dsn=DBI:mysql:db;host=handalak.com
  user=sherzodr
</pre>
<p>Neat, huh? Supported syntax keywords are &quot;ini&quot;, &quot;simple&quot; or &quot;http&quot;. Currently there is no support for creating simplified ini-files.</p> <h3>MULTIPLE VALUES</h3>
<p>Ever wanted to define array of values in your single configuration variable? I have! That's why Config::Simple supports this fancy feature as well. Simply separate your values with a comma:</p>

<pre>  Files hp.cgi, template.html, styles.css
</pre>
<p>Now <b>param()</b> method returns an array of values:</p>

<pre>  @files = $cfg-&gt;param(&quot;Files&quot;);
  unlink $_ for @files;
</pre>
<p>If you want a comma as part of a value, enclose the value(s) in double quotes:</p>

<pre>  CVSFiles &quot;hp.cgi,v&quot;, &quot;template.html,v&quot;, &quot;styles.css,v&quot;
</pre>
<p>In case you want either of the values to hold literal quote (&quot;), you can escape it with a backlash:</p>

<pre>  SiteTitle &quot;sherzod \&quot;The Geek\&quot;&quot;
</pre> <h3>TIE INTERFACE</h3>
<p>If OO style intimidates you, and import_from() is too simple for you, Config::Simple also supports <b>tie()</b> interface. This interface allows you to <b>tie()</b> an ordinary Perl hash to the configuration file. From that point on, you can use the variable as an ordinary Perl hash.</p>

<pre>  tie %Config, &quot;Config::Simple&quot;, 'app.cfg';
  # Using %Config as an ordinary hash
  print &quot;Username is '$Config{User}'\n&quot;;
  $Config{User} = 'sherzodR';
</pre>
<p>The difference between &quot;import_from($file, \%Hash)&quot; is, all the changes you make to the hash after <b>tie()</b>ing it, will also reflect in the configuration file object. If <b>autosave()</b> was turned on, they will also be written back to file:</p>

<pre>  tie %Config, &quot;Config::Simple&quot;, &quot;app.cfg&quot;;
  tied(%Config)-&gt;autosave(1);
</pre>
<p>To access the method provided in OO syntax, you need to get underlying Config::Simple object. You can do so with <b>tied()</b> function:</p>

<pre>  tied(%Config)-&gt;write();
</pre>
<p>WARNING: tie interface is experimental and not well tested yet. Let me know if you encounter a problem.</p> <h2>MISCELLANEOUS</h2> <h3>CASE SENSITIVITY</h3>
<p>By default, configuration file keys and values are case sensitive. Which means, $cfg-&gt;param(&quot;User&quot;) and $cfg-&gt;param(&quot;user&quot;) are referring to two different values. But it is possible to force Config::Simple to ignore cases all together by enabling &quot;-lc&quot; switch while loading the library:</p>

<pre>  use Config::Simple ('-lc');
</pre>
<p>WARNING: If you call <b>write()</b> or <b>save()</b>, while working on &quot;-lc&quot; mode, all the case information of the original file will be lost. So use it if you know what you're doing.</p> <h3>USING QUOTES</h3>
<p>Some people suggest if values consist of none alpha-numeric strings, they should be enclosed in double quotes. Well, says them! Although Config::Simple supports parsing such configuration files already, it doesn't follow this rule while writing them. If you really need it to generate such compatible configuration files, &quot;-strict&quot; switch is what you need:</p>

<pre>  use Config::Simple '-strict';
</pre>
<p>Now, when you write the configuration data back to files, if values hold any none alpha-numeric strings, they will be quoted accordingly. All the double quotes that are part of the value will be escaped with a backslash.</p> <h3>EXCEPTION HANDLING</h3>
<p>Config::Simple doesn't believe in dying that easily (unless you insult it using wrong syntax). It leaves the decision to the programmer implementing the library. You can use its <b>error()</b> - class method to access underlying error message. Methods that require you to check for their return values are <b>read()</b> and <b>write()</b>. If you pass filename to <b>new()</b>, you will need to check its return value as well. They return any true value indicating success, undef otherwise:</p>

<pre>  # following new() always returns true:
  $cfg = new Config::Simple();
  # read() can fail:
  $cfg-&gt;read('app.cfg') or die $cfg-&gt;error();
  # following new() can fail:
  $cfg = new Config::Simple('app.cfg') or die Config::Simple-&gt;error();
  # import_from() calls read(), so it can fail:
  Config::Simple-&gt;import_from('app.cfg', \%Config) or die Config::Simple-&gt;error();
  # write() may fail:
  $cfg-&gt;write() or die $cfg-&gt;error();
  # tie() may fail, since it calls new() with a filename
  tie %Config, &quot;Config::Simple&quot;, 'app.cfg' or die Config::Simple-&gt;error();
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>- constructor. Optionally accepts several arguments. Returns Config::Simple object. Supported arguments are <b>filename</b>, <b>syntax</b>, <b>autosave</b>. If there is a single argument, will be treated as the name of the configuration file.</dd> 
<dt>autosave([$bool])</dt> 
<dd>- turns 'autosave' mode on if passed true argument. Returns current autosave mode if used without arguments. In 'autosave' mode Config::Simple writes all the changes back to its file without you having to call <b>write()</b> or <b>save()</b></dd> 
<dt><b>read()</b></dt> 
<dd>- accepts name of the configuration file to parse. Before that, it tries to guess the syntax of the file by calling <b>guess_syntax()</b> method. Then calls either of <b>parse_ini_file()</b>, <b>parse_cfg_file()</b> or <b>parse_http_file()</b> accordingly. If the name of the file is provided to the constructor - <b>new()</b>, there is no need to call <b>read()</b>.</dd> 
<dt>param([$name], [$value])</dt> 
<dd>- used for accessing and updating configuration variables. If used with no arguments returns all the available names from the configuration file.</dd> 
<dt>delete($name)</dt> 
<dd>- deletes a variable from a configuration file. $name has the same meaning and syntax as it does in param($name)</dd> 
<dt><b>clear()</b></dt> 
<dd>- clears all the data from the object. Calling <b>save()</b> or turning <b>autosave()</b> on results in an empty configuration file as well.</dd> 
<dt><b>vars()</b></dt> 
<dd>- depending on the context used, returns all the values available in the configuration file either as a hash or a reference to a hash</dd> 
<dt>import_names([$NS])</dt> 
<dd>- imports all the names from the configuration file to the caller's name space. Optional argument, if passed, will be treated as the name space variables to be imported into. All the names will be uppercased. Non-alphanumeric strings in the values will be underscored</dd> 
<dt>import_from($file, \%hash | $NS)</dt> 
<dd>- class method. If the second argument is a reference to an existing hash, it will load all the configuration contents into that hash. If the second argument is a string, it will be treated as the name space variables should be imported into, just like <b>import_names()</b> does.</dd> 
<dt>get_block($name)</dt> 
<dd>is mostly used for accessing blocks in ini-styled configuration files. Returns a hashref of all the key/value pairs of a given block. Also supported by <b>param()</b> method with the help of &quot;-block&quot; option:  <pre>  $hash = $cfg-&gt;get_block('Project');
  # is the same as saying:
  $hash = $cfg-&gt;param(-block=&gt;'Project');
    </pre> </dd> 
<dt>set_block($name, $values)</dt> 
<dd>used in assigning contents to a block in ini-styled configuration files. $name should be the name of a [block], and $values is assumed to be a hashref mapping key/value pairs. Also supported by <b>param()</b> method with the help of &quot;-block&quot; and &quot;-value&quot; (or &quot;-values&quot;) options:  <pre>  $cfg-&gt;set_block('Project', {Count=&gt;3, 'Multiple Column' =&gt; 20});
  # is the same as:
  $cfg-&gt;param(-block=&gt;'Project', -value=&gt;{Count=&gt;3, 'Multiple Column' =&gt; 20});
    </pre> <p>Warning: all the contents of a block, if previously existed will be wiped out. If you want to set specific key/value pairs, use explicit method:</p>  <pre>  $cfg-&gt;param('Project.Count', 3);
    </pre> </dd> 
<dt><b>as_string()</b></dt> 
<dd>- returns the configuration file as a chunk of text. It is the same text used by <b>write()</b> and <b>save()</b> to store the new configuration file back to file.</dd> 
<dt><b>write()</b></dt> 
<dd>- writes the configuration file into disk. Argument, if passed, will be treated as the name of the file configuration variables should be saved in.</dd> 
<dt><b>save()</b></dt> 
<dd>- same as <b>write()</b>.</dd> 
<dt><b>dump()</b></dt> 
<dd>- for debugging only. Dumps the whole Config::Simple object using Data::Dumper. Argument, if passed, will be treated as the name of the file object should be dumped in. The second argument specifies amount of indentation as documented in Data::Dumper manual. Default indent size is 2.</dd> 
<dt><b>error()</b></dt> 
<dd>- returns the last error message from read/write or import_* operations.</dd>
</dl> <h2>TODO</h2>
<ul> <li>Support for lines with continuation character, '\'. Currently its support is restricted and quite possibly buggy.</li> <li>Retaining comments while writing the configuration files back and/or methods for manipulating comments. Everyone loves comments!</li> <li>Retain the order of the blocks and other variables in the configuration files.</li>
</ul> <h2>BUGS</h2>
<p>Submit bugs and possibly patches to Sherzod B. Ruzmetov &lt;sherzodr@cpan.org&gt;.</p> <h2>CREDITS</h2>
<dl> 
<dt>Michael Caldwell (mjc@mjcnet.com)</dt> 
<dd>whitespace support, &quot;-lc&quot; switch and for various bug fixes</dd> 
<dt>Scott Weinstein (Scott.Weinstein@lazard.com)</dt> 
<dd>bug fix in TIEHASH</dd> 
<dt>Ruslan U. Zakirov &lt;cubic@wr.miee.ru&gt;</dt> 
<dd>default name space suggestion and patch</dd> 
<dt>Hirosi Taguti</dt> 
<dd><b>import_names()</b> and <b>import_from()</b> idea.</dd> 
<dt>Vitaly Kushneriuk</dt> 
<dd>for bug fixes and suggestions</dd>
</dl> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 2002-2003 Sherzod B. Ruzmetov.
  This software is free library. You can modify and/or distribute it
  under the same terms as Perl itself
</pre> <h2>AUTHOR</h2>
<pre>  Sherzod B. Ruzmetov E&lt;lt&gt;sherzodr@cpan.orgE&lt;gt&gt;
  URI: http://author.handalak.com
</pre> <h2>SEE ALSO</h2>
<p>Config::General, Config::Simple, Config::Tiny</p>
