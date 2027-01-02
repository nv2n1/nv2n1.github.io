---
title: "Parse::PlainConfig(3)"
name: "parse-plainconfig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-plainconfig/"
description: "Parse::PlainConfig – Configuration file class"
---

<p>Parse::PlainConfig – Configuration file class</p> <h2>VERSION</h2>
<p>$Id: lib/Parse/PlainConfig.pm, 3.07 2024/01/10 13:32:06 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<h3>SAMPLE CONFIG CLASS</h3><pre><code>  package MyConfig;
  use Parse::PlainConfig;
  use Parse::PlainConfig::Constants;
  use base qw(Parse::PlainConfig);
  use vars qw(%_globals %_parameters %_prototypes);
  %_globals = (
        'comment'        =&gt; '#',
        'delimiter'      =&gt; ':',
        'list delimiter' =&gt; ',',
        'hash delimiter' =&gt; '=&gt;',
        'subindentation' =&gt; 4,
        'here doc'       =&gt; 'EOF',
      );
  %_parameters = (
      'daemon ports'    =&gt; PPC_ARRAY,
      'banner'          =&gt; PPC_HDOC,
      'user'            =&gt; PPC_SCALAR,
      'group'           =&gt; PPC_SCALAR,
      'database'        =&gt; PPC_HASH,
      'acls'            =&gt; PPC_HASH,
      );
  %_prototypes = (
      'define net'      =&gt; PPC_ARRAY,
      );
  1;
  __DATA__
  # This is the default configuration for MyConfig.
  # Newly created objects based on this class will 
  # inherit the below configuration as default values.
  #
  # daemon ports:  list of ports to listen on
  daemon ports:  8888, 9010
  # banner:  default banner to display on each connection
  banner: 
      ********  WARNING  ********
         You are being watched
      ********  WARNING  ********  
  EOF
  user: nobody
  group: nogroup
  database:
      host =&gt; localhost,
      db   =&gt; mydb,
      user =&gt; dbuser,
      pass =&gt; dbpass
  define net loopback: 127.0.0.1/8, ::1/128
  define net localnet: 192.168.0.0/24, 192.168.35.0/24
  define net nonlocal:  ! 192.168.0.0/16
  acls:  loopback =&gt; allow, localnet =&gt; allow, nonlocal =&gt; deny
  __END__
  =head1 NAME
  normal pod text can be put here...</code></pre><h3>SAMPLE OBJECT USAGE</h3><pre><code>  $config = new MyConfig;
  print "default user: ", $config-&gt;get('user'), "\n";
  print "default group: ", $config-&gt;get('group'), "\n";
  # Override value
  $config-&gt;set('user', 'root');
  # Get config from a file
  $rv = $config-&gt;read($filename);
  # Parse config from in-memory text
  $rv = $config-&gt;parse(@lines);
  # Prototyps are accessed like parameters
  @localnets = $config-&gt;get('localnet');
  # Reset config values back to class defaults
  $config-&gt;reset;
  # Print default config file
  print $config-&gt;default;</code></pre><h2>DESCRIPTION</h2>
<p><b>Parse::PlainConfig</b> provides a simple way to write a config object class that supports all the basic primitive data types (scalar, array, and hashes) while allowing for arbitrary delimiters, comment characters, and more.</p>
<p>The use of a <b>__DATA__</b> block to merge your default config not only provides for a reference config but a convenient way to set default values for parameters and prototypes. Use of <b>__END__</b> also allows you to append your standard POD text to allow for the creation of man pages documenting your configuration options.</p>
<p>The parser supports the use of &quot;include {filename|glob}&quot; syntax for splitting configuration parameters amongst multiple config files. Even without it every call to read or parse only applies new settings on top of the existing set, allowing you to aggregate multiple config file parameters into one set of parameters.</p>
<p>Unlike previous versions of this module <b>Parse::PlainConfig</b> is strictly a parser, not a generator. That functionality never seem to be used enough to be worth maintaining with this upgrade. For backwards compatibility the old Parser/Generator is still included under the new namespace Parse::PlainConfig::Legacy. Updating legacy scripts to use that package name instead should keep everything working.</p>
<p><b>Parse::PlainConfig</b> is a subclass of Class::EHierarchy, and all parameters are public properties allowing access to the full set of data-aware methods provided by that module (such as <b>merge</b>, <b>empty</b>, <b>pop</b>, <b>shift</b>, and others).</p>
<p>I/O is also done in a platform-agnostic manner, allowing parsed values to read reliably on any platform regardless of line termination style used to author the config file.</p> <h2>SUBCLASSING</h2>
<p>All parsing objects are now subclasses of Parse::PlainConfig tuned for a specific style and a known list of parameters and/or prototypes. This makes coding for config file parsing extremely simple and convenient.</p>
<p>Control of the parser is performed by setting values in three class hashes:</p> <h3>%_globals</h3>
<p>The <b>%_globals</b><b></b> hash is primarily used to specify special character sequences the parser will key to identify comments and the various parameters and data types. The following key/value are supported:</p>

<pre>    Key             Default   Description
    ---------------------------------------------------------------
    comment         #         Character(s) used to denote comments
    delimiter       :         Parameter/value delimiter
    list delimiter  ,         Ordinal array values delimiter
    hash delimiter  =&gt;        Hash values' key/value pair delimiter
    subindentation  4         Default level of indentation to 
                              expect for line continuations
    here doc        EOF       Token used for terminating here doc
                              parameter values
</pre>
<p>If all of the defaults are acceptable this hash can be omitted entirely.</p>
<p>Note that the <i>subindentation</i> is merely advisory, any additional level of subindentation on line continuations will work. What this does, however, is trim up to that amount of preceding white space on each line within a here-doc. This allows one to indent blocks of text to maintain the visual flow of the config file, while still allowing the editor the use of all columns in the display.</p> <h3>%_parameters</h3>
<p>The <b>%_parameters</b><b></b> hash is used to list all of the formal parameters recognized by this config object. All parameters must be one of four data types:</p>

<pre>    Type        Description
    ----------------------------------------------------------------
    PPC_SCALAR  Simple strings
    PPC_ARRAY   Arrays/lists
    PPC_HASH    Hashes/Associative arrays
    PPC_HDOC    Essentially a PPC_SCALAR that preserves formatting
</pre>
<p>All but <b>PPC_HDOC</b> will trim leading/trailing white space and collapse all lines into a single line for parsing. That means that no string, ordinal value, key, or associative value can have embedded line breaks. You can, however, have delimiter characters as part of any values as long as they are encapusated in quoted text or escaped.</p>
<p><b>PPC_HDOC</b> will preserve line breaks, but will trim leading white space on each line up to the value given to <b>$_globals</b><b>{subindentation}</b>.</p> <h3>%_prototypes</h3>
<p><b>%_prototypes</b><b></b> exist to allow for user-defined parameters that fall outside of the formal parameters in <b></b><b>%_parameters</b><b></b>. ACLs, for instance, are often of indeterminate number and naming, which is a perfect use-case for prototypes.</p>
<p>Like parameters prototypes are assigned a data type. Unlike parameters prototypes are assigned types based on a declarative preamble since the the name (or token) is not known in advance.</p>
<p>To continue with the ACL example we could define a prototype like so:</p>

<pre>    %_prototypes = ( 'define acl' =&gt; PPC_ARRAY );
</pre>
<p>The config editor could then define any number of ACLs:</p>

<pre>    define acl loopback 127.0.0.1/8
    define acl localnet 192.168.0.0/24,192.168.1.0/24
</pre>
<p>Once parsed those ACL parameters can then be accessed simply by their unique token:</p>

<pre>    @localnets = $config-&gt;get('localnet');
</pre> <h3>NOTES ON SUBCLASSING</h3>
<p>The above section provided the rudimentaries of subclassing Parse::PlainConfig, but this module also subclassing your config modules as well, including multiple inheritance. This can allow you to have a single config that can consolidate multiple configurations in a single file. There's only a few rules to observe:</p>
<ul> <li>All configs must use the same global parsing parameters</li> <li>Each property and prototype should use be declared in one specific class to avoid conflicts with data types and potential defaults in the DATA block</li> <li>Defaults from each class will be applied from the top down, and left to right. This means that the top level parent class'es data block will be parsed first, then each subsequent child class, and the final subclass, last.</li>
</ul> <h2>CONFIG FILE FORMAT RULES</h2>
<p>This module is intended to provide support for parsing human-readable config files, while supporting basic data structures and delimiter flexibility. That said, there are a few basic rules by which the parser operates.</p>
<p>Note that the use <b>__DATA__</b> and/or <b>__END__</b> blocks are entirely optional.</p> <h3>DELIMITERS</h3>
<p>Delimiters must be unique. You cannot use the same character(s) for both list delimiters and hash key/value pair delimiters, for instance. That said, the parser is very forgiving on the use of whitespace around all delimiters, even if one of your delimiters is literally a space.</p>
<p>Hash and array delimiters can be embedded in elements as long as they're quoted or escaped appropriately. Those elements are split using Text::ParseWords' quotewords function.</p> <h3>LINE CONTINUATIONS</h3>
<p>Parameters values may need to be, by necessity, longer than a single line. This is fully supported for all data types. All that is needed that the line continuations be at least one space more indented than the preceding line. Empty lines are considered to be line breaks which terminate the parameter value. Likewise, a line that is indented equal or less than the parameter declaration line implies a new block of content.</p>
<p>There is one exception to that rule: here docs. If you need to preserve formatting, which can include line breaks, the use of here docs will suck in everything up to the next here doc EOF token. The entire here doc, however, is treated as scalar value for purposes of parameter storage.</p> <h3>COMMENTS</h3>
<p>Comments can be any sequence of characters, but must be on a line by themselves. Preceding white space is allowed.</p> <h3>PARAMETER NAMES</h3>
<p>Given that parameters are actually formal object properties it could go without saying that each parameter must be uniquely named. Parameters names can include white space or other miscellaneous punctuation.</p> <h3>PROTOTYPES</h3>
<p>Prototypes allow for the dynamic creation of parameters. There are a few caveats in their usage, however. Prototypes are specified through a unique preamble followed by a unique token. Unlike parameter names this token cannot have embedded white space. But like parameters they are specified by that unique token (minus the preamble) during get and set operations.</p>
<p>Since these dynamic properties are also formal properties the token must not be in use as a formal property. In other words, all prototype tokens and parameter names must be unique as a set.</p>
<p>Parsing errors will be generated if the token occurs as a formal parameter. It will also be generated if you attempt to redfine a token as a different type of data structure.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>  $conf = new MyConfig;
</pre>
<p>This creates a new config object based on the specified config class, initialized with the defaults merged in <b>__DATA__</b>. No additional arguments are supported. This will fail if the default config is invalid in any way.</p> <h3>settings</h3>
<pre>  $settings = $config-&gt;settings;
</pre>
<p>This provides a reference to the engine settings object from which you can interrogate various settings such as delimiters, etc. The full set of methods supported by the settings object is documented in Parse::PlainConfig::Settings.</p> <h3>default</h3>
<pre>   $text  = $config-&gt;default;
   @lines = $config-&gt;default;
</pre>
<p>This returns the text of the default configuration file embedded in the <b>__DATA__</b> section of the config class.</p> <h3>get</h3>
<pre>  $val = $config-&gt;get($parameter);
  @val = $config-&gt;get($parameter);
  %val = $config-&gt;get($parameter);
</pre>
<p>This returns the store value(s) for the specified parameter. It is essentially the same as using the parent class property method, although this will not cause the program to croak like property does. It will carp, instead.</p> <h3>set</h3>
<pre>  $rv = $config-&gt;set($parameter);
  $rv = $config-&gt;set($parameter, $newval);
  $rv = $config-&gt;set($parameter, @newval);
  $rv = $config-&gt;set($parameter, %newval);
</pre>
<p>This method sets the desired parameter to the newly specified value(s). If no values are provided it will assume that you wish to set scalars to <b>undef</b> or empty arrays and hashes.</p> <h3>parse</h3>
<pre>  $rv = $config-&gt;parse($text);
  $rv = $config-&gt;parse(@lines);
</pre>
<p>This will parse and set any parameters or prototypes found in the content. It will return false if any parsing errors are found (spurious text, etc.) but will extract everything of intelligible value it can.</p> <h3>read</h3>
<pre>  $rv = $config-&gt;read($filename);
  $rv = $config-&gt;read(@files);
  $rv = $config-&gt;read($pglob);
  $rv = $config-&gt;read(*fh);
</pre>
<p>This method will attempt to read every file passed to it, whether it be passed by file name, file handle, Paranoid::Glob, or objec reference support I/O functions. Fair warning: this does observe file locking semantics (flock) and it will close any file handles passed to it after consuming the content.</p>
<p>Also note that this method uses Paranoid::IO::Line, which implements protections against memory-utilization attacks. You may need to adjust the following parameters depending on the size of your config files:</p>

<pre>  use Paranoid::IO qw(PIOMAXFSIZE PIOBLKSIZE);
  use Paranoid::IO qw(PIOMAXLNSIZE);
  # Adjust read block size for performance
  PIOBLKSIZE = 16 * 1024;
  # Allow file sizes up to 128KB
  PIOMAXFSIZE = 128 * 1024;
  # Allow individual lines to be 4KB long
  PIOMAXLNSIZE = 4 * 1024;
</pre> <h3>reset</h3>
<pre>  $rv = $config-&gt;reset;
</pre>
<p>This method emptys the contents of all parameters and prototypes, then applies the default settings as found in <b>__DATA__</b>.</p> <h3>prototyped</h3>
<pre>    @protos = $config-&gt;prototyped;
    @protos = $config-&gt;prototyped($preamble);
</pre>
<p>This method returns a list of properties that were defined as the result of prototypes. With no arguments it returns all properties that were defined. With an argument it returns only those properties that were defined by that specific prototype preamble.</p> <h3>error</h3>
<pre>    $errStr = $config-&gt;error;
</pre>
<p>Returns the last error that occurred. Note that this isn't reset between method invocations.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Class::EHierarchy</dd> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Glob</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd> 
<dt>o</dt> 
<dd>Paranoid::IO::Line</dd> 
<dt>o</dt> 
<dd>Paranoid::Input</dd> 
<dt>o</dt> 
<dd>Parse::PlainConfig::Constants</dd> 
<dt>o</dt> 
<dd>Parse::PlainConfig::Settings</dd> 
<dt>o</dt> 
<dd>Text::ParseWords</dd> 
<dt>o</dt> 
<dd>Text::Tabs</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Through the use of <b>Paranoid::Debug</b> this module will produce internal diagnostic output to STDERR. It begins logging at log level 6. To enable debugging output please see the pod for Paranoid::Debug.</p>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is licensed under the same terms as Perl, itself. Please see http://dev.perl.org/licenses/ for more information.</p>
<p>(c) 2002 - 2023, Arthur Corliss (corliss@digitalmages.com)</p>
