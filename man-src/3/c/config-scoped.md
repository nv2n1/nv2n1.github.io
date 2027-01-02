---
title: "Config::Scoped(3)"
name: "config-scoped"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-scoped/"
description: "Config::Scoped – feature rich configuration file parser"
---

<p>Config::Scoped – feature rich configuration file parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Scoped;
  $cs = Config::Scoped-&gt;new( file =&gt; $config_file, ... );
  $cfg_hash = $cs-&gt;parse;</code></pre><h2>ABSTRACT</h2>
<p><b>Config::Scoped</b> is a configuration file parser.</p> <h3>Features</h3>
<ul> <li>recursive data structures with scalars, lists, and hashes</li> <li>simplified syntax with minimal punctuation</li> <li>parses many Perl data structures without <b>eval</b>, <b>do</b> or <b>require</b></li> <li>Perl quoting syntax: single quotes (<b>''</b>), double quotes(<b>&quot;&quot;</b>), and here-docs (<b>&lt;&lt;EOF</b>)</li> <li>Perl code evaluation in <b>Safe</b> compartments</li> <li>parses ISC named and dhcpd config files</li> <li>include files with recursion checks</li> <li>controlled macro expansion in double quoted tokens</li> <li>lexically scoped parameter assignments and directives</li> <li>duplicate macro, parameter, and declaration checks</li> <li>file permission and ownership safety checks</li> <li>fine control over error checking</li> <li>error messages report config file names and line numbers</li> <li>exception-based error handling</li> <li>based on <b>Parse::RecDescent</b></li> <li>configuration caching with MD5 checksums on the original files</li> <li>may be subclassed to build parsers with specialized features</li>
</ul> <h2>REQUIRES</h2>
<ul> <li><b>Parse::RecDescent</b></li> <li><b>Error</b></li>
</ul> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Config::Scoped-&gt;new</b></dt> 
<dd> <pre>  $cs = Config::Scoped-&gt;new(
    file     =&gt; $config_file,
    lc       =&gt; $lc,
    safe     =&gt; $compartment,
    warnings =&gt; $warnings,
    your_key =&gt; $your_value, { ... },
  );
    </pre> <p>Creates and returns a new <b>Config::Scoped</b> object. The following parameters are optional.</p> </dd>
</dl> <dl> 
<dt><b>$config_file</b><b></b></dt> 
<dd>The configuration file to parse. If omitted, then a <b>$config_string</b><b></b> must be provided to the <b>parse</b> method (see below).</dd> 
<dt><b>$lc</b><b></b></dt> 
<dd>If true, all declaration and parameter names will be converted to lower case.</dd> 
<dt><b>$compartment</b><b></b></dt> 
<dd>A <b>Safe</b> compartment for evaluating Perl code blocks in the configuration file. Defaults to a <b>Safe</b> compartment with no extra shares and the <b>:default</b> operator tag.</dd> 
<dt><b>$warnings</b><b></b></dt> 
<dd>may be the literal string <b>'on'</b> or <b>'off'</b> to set all warnings simultan. <p>Or define a hash reference with the following keys to set each warning as specified.</p>  <pre>  $warnings = { declaration  =&gt; 'off',
                digests      =&gt; 'off',
                macro        =&gt; 'off',
                parameter    =&gt; 'off',
                permissions  =&gt; 'off',
                your_warning =&gt; 'off',
 };
    </pre> <p>All warnings are on by default.</p> </dd> 
<dt><b>Arbitrary key/value pairs</b></dt> 
<dd>will be stored in the <b>$cs</b><b></b> object. This is useful primarily for subclassing.</dd>
</dl> 
<dl> 
<dt><b>$cs</b><b>-&gt;parse</b></dt> 
<dd> <pre>    $cfg_hash = $cs-&gt;parse;
    $cfg_hash = $cs-&gt;parse(text =&gt; $config_string);
    </pre> <p>Parses the configuration and returns a reference to the config hash.</p> <p>The first form parses the <b>$config_file</b><b></b> that was provided to the constructor. If <b></b><b>$config_file</b><b></b> was not provided to the constructor, this form <b>die</b>s.</p> <p>The second form parses the <b>$config_string</b><b></b>.</p> <p>This method must only be called once.</p> </dd> 
<dt><b>$cs</b><b>-&gt;store_cache</b></dt> 
<dd> <pre>    $cs-&gt;store_cache;
    $cs-&gt;store_cache(cache =&gt; $cache_file);
    </pre> <p>Stores the config hash on disk for rapid retrieval. If <b>$config_file</b><b></b> was provided to the constructor, then the stored form includes checksums of <b></b><b>$config_file</b><b></b> and any included files.</p> <p>The first form writes to <b>$config_file</b><b>.dump</b> The second form writes to <b></b><b>$cache_file</b><b></b>.</p> <p>If <b>$config_file</b><b></b> was not provided to the constructor, the first form <b>die</b>s.</p> </dd> 
<dt><b>$cs</b><b>-&gt;retrieve_cache</b></dt> 
<dd> <pre>    $cfg_hash = $cs-&gt;retrieve_cache;
    $cfg_hash = $cs-&gt;retrieve_cache&gt;(cache =&gt; $cache_file);
    </pre> <p>Retrieves the <b>$config</b><b></b> hash from a file that was created by <b>store_cache</b>.</p> <p>The first form reads <b>$config_file</b><b>.dump</b> The second form reads <b></b><b>$cache_file</b><b></b>.</p> <p>If <b>$config_file</b><b></b> was not provided to the constructor, the first form <b>die</b>s.</p> <p>The stored file is subject to <b>digests</b> and <b>permissions</b> checks.</p> </dd> 
<dt><b>$cs</b><b>-&gt;set_warnings</b></dt> 
<dd> <pre>    $cs-&gt;set_warnings(name =&gt; $name, switch =&gt; 'on|off');
    </pre> <p>Change warning for <b>$name</b><b></b> after construction.</p> </dd> 
<dt><b>$cs</b><b>-&gt;warnings_on</b></dt> 
<dd> <pre>    $on = $cs-&gt;warnings_on(name =&gt; $name);
    </pre> <p>Returns true if warning <b>$name</b><b></b> is on. This is useful primarily for subclassing.</p> </dd>
</dl> <h2>EXCEPTIONS</h2>
<p>All methods <b>die</b> on error.</p>
<p><b>Config::Scoped::Error</b> defines a hierarchy of classes that represent <b>Config::Scoped</b> errors. When a method detects an error, it creates an instance of the corresponding class and throws it. The error classes are all subclasses of <b>Config::Scoped::Error</b>. See Config::Scoped::Error for the complete list.</p>
<p>If the exception is not caught, the program terminates, and <b>Config::Scoped</b> prints the config file name and line number where the error was detected to <b>STDERR</b>.</p> <h2>CONFIG FILE FORMAT</h2>
<p><b>Config::Scoped</b> parses configuration files.</p>
<p>If we have a config file like</p>

<pre>  % cat host.cfg
  host {
      name = cpan.org
      port = 22
  }
  %
</pre>
<p>we can parse it into Perl with code like</p>

<pre>    $cs = Config::Scoped-&gt;new( file =&gt; 'host.cfg' );
    $cfg_hash = $cs-&gt;parse;
</pre>
<p>The result is always a hash ref. We'll call this the <b>config hash</b>, and its contents for the example file above is:</p>

<pre>    $cfg_hash = {
       host =&gt; {
          name =&gt; 'cpan.org',
          port =&gt; 22,
       }
      }
</pre> <h3>Config files and config strings</h3>
<p>As described, <b>Config::Scoped</b> can obtain a configuration from a <b>$config_file</b><b></b>, passed to the constructor, or from a <b></b><b>$config_string</b><b></b>, passed to the <b>parse</b> method. For simplicity, we'll talk about parsing configuration files, distinguishing configuration strings only when necessary.</p> <h3>File layout</h3>
<p>Config files are free-form text files. Comments begin with <b>#</b>, and extend to the end of the line.</p> <h3>Declarations</h3>
<p>The top-level elements of a config file are called <b>declarations</b>. A declaration consists of a name, followed by a block</p>

<pre>  foo {
  }
  bar {
  }
</pre>
<p>The declaration names become keys in the config hash. The value of each key is another hash ref. The config shown above parses to</p>

<pre>    $cfg_hash = {
       foo =&gt; {},
       bar =&gt; {},
      }
</pre>
<p>You can create additional levels in the config hash simply by listing successive declaration names before the block. This config</p>

<pre>  dog hound {
  }
  dog beagle {
  }
  cat {
  }
</pre>
<p>parses to</p>

<pre>    $cfg_hash = {
       dog =&gt; {
          hound  =&gt; {},
          beagle =&gt; {},
       },
       cat =&gt; {}
      }
</pre>
<p>Declarations may not be nested.</p> <h3>Parameters</h3>
<p>The ultimate purpose of a configuration file is to provide data values for a program. These values are specified by <b>parameters</b>.</p>
<p>Parameters have the form</p>

<pre>  name = value
</pre>
<p>and go inside declaration blocks. The</p>

<pre>  name = value
</pre>
<p>parameters in a spec file become key and value pairs inside the declaration hashes in Perl code.</p>
<p>For example, this configuration</p>

<pre>  dog {
      legs  = 4
      wings = 0
  }
  bird {
      legs  = 2
      wings = 2
  }
</pre>
<p>parses to</p>

<pre>    $cfg_hash = {
       dog =&gt; {
          legs  =&gt; 4,
          wings =&gt; 0,
       },
       bird =&gt; {
          legs  =&gt; 2,
          wings =&gt; 2,
       }
      }
</pre>
<p><b>Parameter values</b> can be <b>scalars</b>, <b>lists</b> or <b>hashes</b>.</p>
<p>Scalar values may be numbers or strings</p>

<pre>  shape = square
  sides = 4
</pre>
<p>Lists values are enclosed in square brackets</p>

<pre>  colors = [ red green blue ]
  primes = [ 2 3 5 7 11 13  ]
</pre>
<p>Hash values are enclosed in curly brackets</p>

<pre>  capitals = {
        England =&gt; London
        France  =&gt; Paris
  }
</pre>
<p>A hash value is also called a <b>hash block</b>.</p>
<p>Lists and hashes can be nested to arbitrary depth</p>

<pre>  Europe {
     currency = euro
     
     cities   = {
        England =&gt; [ London Birmingham Liverpool ]
        France  =&gt; [ Paris Canne Calais ]
     }
   }
</pre>
<p>parses to</p>

<pre>    $cfg_hash = {
       Europe =&gt; {
          currency =&gt; 'euro',
          cities =&gt; {
             England =&gt; [ 'London', 'Birmingham', 'Liverpool' ],
             France  =&gt; [ 'Paris',  'Canne',      'Calais' ],
          }
       }
      }
</pre>
<p>The <b>Config::Scoped</b> data syntax is similar to the Perl data syntax, and <b>Config::Scoped</b> will parse many Perl data structures. In general, <b>Config::Scoped</b> requires less punctuation that Perl. Note that <b>Config::Scoped</b> allows arrow (<b>=&gt;</b>) or equals (<b>=</b>) between hash keys and values, but not comma (<b>,</b>)</p>

<pre>  capitals = { England =&gt; London        # OK
               France  =  Paris         # OK
               Germany ,  Berlin        # error
             }
</pre> <h3>_GLOBAL</h3>
<p>If a config file contains no declarations at all</p>

<pre>  name = cpan.org
  port = 22
</pre>
<p>then any parameters will be placed in a <b>_GLOBAL</b> declaration in the config hash</p>

<pre>   $cfg_hash = {
      _GLOBAL =&gt; {
         name =&gt; 'cpan.org',
         port =&gt; 22,
      }
     }
</pre>
<p>This allows very simple config files with just parameters and no declarations.</p> <h3>Blocks, scoping and inheritance</h3>
<p>Each declaration block in a config file creates a lexical scope. Parameters inside a declaration are scoped to that block. Parameters are inherited by all following declarations within their scope.</p>
<p>If all your animals have four legs, you can save some typing by writing</p>

<pre>    legs = 4
    cat {}
    dog {}
</pre>
<p>which parses to</p>

<pre>   $cfg_hash = {
      cat =&gt; { legs =&gt; 4 },
      dog =&gt; { legs =&gt; 4 },
     }
</pre>
<p>If some of your animals have two legs, you can create additional scopes with anonymous blocks to control inheritance</p>

<pre>    {
      legs = 4
      cat {}
      dog {}
    }
    {
      legs = 2
      bird {}
    }
</pre>
<p>parses to</p>

<pre>   $cfg_hash = {
      cat  =&gt; { legs =&gt; 4 },
      dog  =&gt; { legs =&gt; 4 },
      bird =&gt; { legs =&gt; 2 },
     }
</pre>
<p>Anonymous blocks may be nested.</p>
<p>Each hash block also creates a scope. The hash does not inherit parameters from outside its own scope.</p> <h3>Perl code evaluation</h3>
<p>If you can't express what you need within the <b>Config::Scoped</b> syntax, your escape hatch is</p>

<pre>  eval { ... }
</pre>
<p>This does a Perl <b>eval</b> on the block, and replaces the construct with the results of the <b>eval</b>.</p>

<pre>  start = eval { localtime }
  foo   = eval { warn 'foo,' if $debug; return 'bar' }
</pre>
<p>The block is evaluated in scalar context. However, it may return a list or hash reference, and the underlying list or hash can become a parameter value.</p>
<p>For example</p>

<pre>  foo {
    list = eval { [ 1 .. 3 ]                 }
    hash = eval { { a =&gt; 1, b =&gt; 2, c =&gt; 3 } }
  }
</pre>
<p>parses to</p>

<pre>   $cfg_hash = {
      foo =&gt; {
         list =&gt; [ 1, 2, 3 ],
         hash =&gt; { a =&gt; 1, b =&gt; 2, c =&gt; 3 },
      }
     }
</pre>
<p>The block is evaluated inside the parser's <b>Safe</b> compartment. Variables can be made available to the <b>eval</b> by sharing them with the compartment.</p>
<p>To set the <b>$debug</b><b></b> variable in the example above, do</p>

<pre>    $compartment     = Safe-&gt;new('MY_SHARE');
    $MY_SHARE::debug = 1;
    $cs = Config::Scoped-&gt;new(
      file =&gt; 'config.txt',
      safe =&gt; $compartment,
    );
    $cfg_hash = $cs-&gt;parse;
</pre>
<p>Only global variables can be shared with a compartment; lexical variables cannot.</p>
<p><b>perl_code</b> is a synonym for <b>eval</b>.</p> <h3>Tokens and quoting</h3>
<p>A <b>token</b> is a</p>
<ul> <li>declaration name</li> <li>parameter name</li> <li>hash key</li> <li>scalar value</li> <li>macro name</li> <li>macro value</li> <li>include path</li> <li>warning name</li>
</ul>
<p>Any token may be quoted.</p>
<p>Tokens that contain special characters must be quoted. The special characters are</p>

<pre>  \s {} [] &lt;&gt; () ; , ' &quot; = # %
</pre>
<p><b>Config::Scoped</b> uses the Perl quoting syntax.</p>
<p>Tokens may be quoted with either single or double quotes</p>

<pre>  a = 'New York'
  b = &quot;New Jersey\n&quot;
</pre>
<p>Here-docs are supported</p>

<pre>  a = &lt;&lt;EOT
  New York
  New Jersey
  EOT
</pre>
<p>but generalized quotes (<b>q()</b>, <b>qq()</b>, etc.) are not. Text in here-docs is regarded as single-quoted if the delimiter is enclosed in single quotes, and double-quoted if the delimiter is enclosed in double quotes or unquoted.</p>
<p>Double-quoted tokens are evaluated as Perl strings inside the parser's <b>Safe</b> compartment. They are subject to the usual Perl backslash and variable interpolation, as well as macro expansion. Variables to be interpolated are passed via the <b>Safe</b> compartment, as shown above in &quot;Perl code evaluation&quot;. If you need a literal <b>$</b> or <b>@</b> in a double-quoted string, be sure to escape it with a backslash (<b>\</b>) to suppress interpolation.</p>
<p>An</p>

<pre>  eval { ... }
</pre>
<p>may appear anywhere that a token is expected. For example</p>

<pre>  foo {
      eval { 'b' . 'c' } = 1
  }
</pre>
<p>parses to</p>

<pre>    $cfg_hash = { foo =&gt; { bc =&gt; 1 } }
</pre> <h2>DIRECTIVES</h2>
<p><b>Config::Scoped</b> has three directives: <b>%macro</b><b></b>, <b></b><b>%warning</b><b></b>, and <b></b><b>%include</b><b></b>.</p> <h3>Macros</h3>
<p><b>Config::Scoped</b> supports macros. A macro is defined with</p>

<pre>  %macro name value
</pre>
<p>Macros may be defined</p>
<ul> <li>at file scope</li> <li>within anonymous blocks</li> <li>within declaration blocks</li> <li>within hash blocks</li>
</ul>
<p>Macros defined within blocks are lexically scoped to those blocks.</p>
<p>Macro substitution occurs</p>
<ul> <li>within <b>any</b> double-quoted text</li> <li>within the <b>entirety</b> of Perl <b>eval</b> blocks</li> <li>nowhere else</li>
</ul> <h3>Include files</h3>
<p><b>Config::Scoped</b> supports include files.</p>
<p>To include one config file within another, write</p>

<pre>  %include path/to/file
</pre>
<p><b>%include</b><b></b> directives may appear</p>
<ul> <li>at file scope</li> <li>within anonymous blocks</li> <li>nowhere else</li>
</ul>
<p>In particular, <b>%include</b><b></b> directives may not appear within declaration blocks or hash blocks.</p>
<p>Parameters and macros in include files are imported to the current scope. You can control this scope with an anonymous block</p>

<pre>  {
    %include dog.cfg
    dog { }  # sees imports from dog.cfg
  }
  bird { }   # does not see imports from dog.cfg
</pre>
<p>Warnings are scoped to the included file and do not leak to the parent file.</p>
<p>Pathnames are either</p>
<ul> <li>absolute</li> <li>relative to the dirname of the current configuration file</li>
</ul>
<p>For example, this config</p>

<pre>    # in configuration file /etc/myapp/global.cfg
    %include shared.cfg
</pre>
<p>includes the file <i>/etc/myapp/shared.cfg</i>.</p>
<p>When parsing a configuration string, the path is relative to the current working directory.</p>
<p>Include files are not actually included as text. Rather, they are processed by a recursive call to <b>Config::Scoped</b>. Subclass implementers may need to be aware of this.</p> <h3>Warnings</h3>
<p><b>Config::Scoped</b> can check for 5 problems with config files</p>
<ul> <li>duplicate declaration names</li> <li>duplicate parameter definitions</li> <li>duplicate macro definitions</li> <li>insecure config file permissions</li> <li>invalid config cache digests</li>
</ul>
<p>The API refers to these as &quot;warnings&quot;, but they are actually errors, and if they occur, the parse fails and throws an exception. For consistency with the API, we'll use the term &quot;warning&quot; in the POD.</p>
<p>The five warnings are identified by five predefined <b>warning names</b></p>
<ul> <li><b>declaration</b></li> <li><b>parameter</b></li> <li><b>macro</b></li> <li><b>permissions</b></li> <li><b>digests</b></li>
</ul>
<p>The <b>permissions</b> check requires that the config file</p>
<ul> <li>be owned by root or the real UID of the running process AND</li> <li>have no group or world write permissions</li>
</ul>
<p>These restrictions help prevent an attacker from subverting a program by altering its config files.</p>
<p>The <b>store_cache</b> method computes MD5 checksums for the config file and all included files. These checksums are stored with the cached configuration.</p>
<p>The <b>retrieve_cache</b> method recomputes the checksums of the files and compares them to the stored values.</p>
<p>The <b>digests</b> check requires that the checksums agree. This helps prevent programs from relying on stale configuration caches.</p>
<p>All warnings are enabled by default.</p>
<p>Warnings can be disabled by passing the <b>warning</b> key to the constructor or with the <b>set_warnings</b> method.</p>
<p>Warnings can also be controlled with the <b>%warnings</b><b></b> directive, which has the form</p>
<p><b>%warnings</b><b></b> [<b>name</b>] <b>off</b>|<b>on</b></p>
<p>A <b>%warnings</b><b></b> directive applies to the <b>name</b>d warning, or to all warnings, if <b>name</b> is omitted.</p>
<p><b>%warnings</b><b></b> directives allow warnings to be turned on and off as necessary throughout the config file. A <b></b><b>%warnings</b><b></b> directive may appear</p>
<ul> <li>at file scope</li> <li>within anonymous blocks</li> <li>within declaration blocks</li> <li>within hash blocks</li>
</ul>
<p>Each <b>%warnings</b><b></b> directive is lexically scoped to its enclosing file or block.</p>
<p>Example</p>

<pre>  legs = 4
  cat  {}
  dog  {}
  bird
  {
      legs = 2
  }
</pre>
<p>fails with a duplicate parameter warning, but</p>

<pre>  legs = 4
  cat  {}
  dog  {}
  bird
  {
      %warnings parameter off;
      legs = 2
  }
</pre>
<p>successfully parses to</p>

<pre>    $cfg_hash = {
        cat  =&gt; { legs =&gt; 4 },
        dog  =&gt; { legs =&gt; 4 },
        bird =&gt; { legs =&gt; 2 },
      }
</pre> <h2>Best practices</h2>
<p>As with all things Perl, there's more than one way to write configuration files. Here are some suggestions for writing config files that are concise, readable, and maintainable.</p> <h3>Perl data</h3>
<p><b>Config::Scoped</b> accepts most Perl data syntax. This allows Perl data to pulled into config files largely unaltered</p>

<pre>  foo
  {
     a = 1;
     b = [ 'red', 'green', 'blue' ];
     c = { x =&gt; 5,
           y =&gt; 6 };
  }
</pre>
<p>However, <b>Config::Scoped</b> doesn't require as much punctuation as Perl, and config files written from scratch will be cleaner without it</p>

<pre>  foo
  {
     a = 1
     b = [ red green blue ]
     c = { x =&gt; 5
           y =&gt; 6 }
  }
</pre> <h3>Anonymous blocks</h3>
<p>Don't use anonymous blocks unless you need to restrict the scope of something. In particular, there is no need for a top-level anonymous block around the whole config file</p>

<pre>  {             # unnecessary
      foo { }
  }
</pre> <h3>Inheritance</h3>
<p>Parameters that are outside of a declaration are inherited by <b>all</b> following declarations in their scope. Don't do this unless you mean it</p>

<pre>  wheels = 4
  car
  {
      # OK
  }
  cat
  {
      # I can haz weelz?
  }
</pre> <h3>Blocks, blocks, we got blocks...</h3>
<p><b>Config::Scoped</b> has four different kinds of blocks</p>
<ul> <li>anonymous</li> <li>declaration</li> <li>eval</li> <li>hash</li>
</ul>
<p>They all look the same, but they aren't, and they have different rules and restrictions. See &quot;CONFIG FILE FORMAT&quot; for descriptions of each.</p> <h3>Macros</h3>
<p>Macros are evil, and <b>Config::Scoped</b> macros are specially evil, because</p>
<ul> <li>they don't respect token boundaries</li> <li>where multiple substitutions are possible, the substitution order is undefined</li> <li>substituted text may or may not be rescanned for further substitutions</li>
</ul>
<p>Caveat scriptor.</p> <h2>SUBCLASSING</h2>
<p><b>Config::Scoped</b> has no formally defined subclass interface. Here are some guidelines for writing subclasses. Implementers who override (or redefine) base class methods may need to read the <b>Config::Scoped</b> sources for more information.</p>
<p>Arbitrary</p>

<pre>  $your_key =&gt; $value
</pre>
<p>pairs may be passed to the <b>Config::Scoped</b> constructor. They will be stored in the <b>$cs</b><b>-&gt;{local}</b> hashref, and methods may access them with code like</p>

<pre>  $cs-&gt;{local}{$your_key}
</pre>
<p>To avoid conflict with existing keys in the <b>local</b> hash, consider distinguishing your keys with a unique prefix.</p>
<p>Arbitrary warning names may be defined, set with <b>new</b> and <b>set_warnings</b>, used in <b>%warnings</b><b></b> directives, and tested with <b>warnings_on</b>. Methods can call <b>warnings_on</b> to find out whether a warning is currently enabled.</p>
<p>All methods throw exceptions (<b>die</b>) on error. The exception object should be a subclass of <b>Config::Scoped::Error</b>. You can use one of the classes defined in <b>Config::Scoped::Error</b>, or you can derive your own. This code</p>

<pre>    Config::Scoped::Error-&gt;throw(
        -file =&gt; $cs-&gt;_get_file(%args),
        -line =&gt; $cs-&gt;_get_line(%args),
        -text =&gt; $message,
    );
</pre>
<p>will generate an error message that reports the location in the config file where the error was detected, rather than a location in Perl code.</p>
<p><b>Config::Scoped</b> performs validation checks on the elements of configuration files (declarations, parameters, macros, etc). Here are the interfaces to the validation methods. Subclasses can override these methods to modify or extend the validation checks.</p>
<dl> 
<dt><b>$macro_value</b><b> = </b><b>$cs</b><b>-&gt;macro_validate&gt;(name =&gt; </b><b>$name</b><b>, value =&gt; </b><b>$value</b><b>)</b></dt> 
<dd>Called for each <b>%macro</b><b></b> directive. <p>Receives the <b>$name</b><b></b> and <b></b><b>$value</b><b></b> from the directive. The returned <b></b><b>$macro_value</b><b></b> becomes the actual value of the macro.</p> <p>If the macro is invalid, throws a <b>Config::Scoped::Error::Validate::Macro</b> exception.</p> </dd> 
<dt><b>$param_value</b><b> = </b><b>$cs</b><b>-&gt;parameter_validate&gt;(name =&gt; </b><b>$name</b><b>, value =&gt; </b><b>$value</b><b>)</b></dt> 
<dd>Called for each parameter definition. <p>Receives the <b>$name</b><b></b> and <b></b><b>$value</b><b></b> from the definition. The returned <b></b><b>$param_value</b><b></b> becomes the actual value of the parameter.</p> <p>If the parameter is invalid, throws a <b>Config::Scoped::Error::Validate::Parameter</b> exception.</p> </dd> 
<dt><b>$cs</b><b>-&gt;declaration_validate(name =&gt; </b><b>$name</b><b>, value =&gt; </b><b>$value</b><b>, tail =&gt; </b><b>$tail</b><b>)</b></dt> 
<dd>Called for each declaration. <p><b>$name</b><b></b> is an array ref giving the chain of names for the declaration block. <b></b><b>$value</b><b></b> is a hash ref containing all the parameters in the declaration block. <b></b><b>$tail</b><b></b> is a hash ref containing all the parameters in any previously defined declaration with the same name(s).</p> <p>For example, the declaration</p>  <pre>  foo bar baz { a=1 b=2 }
    </pre> <p>leads to the call</p>  <pre>  $cs-&gt;declaration_validate(name  =&gt; [ qw(foo bar baz) ],
                                value =&gt; { a =&gt; '1', b =&gt; '2' },
                                tail  =&gt; $cs-&gt;{local}{config}{foo}{bar}{baz});
    </pre> <p>The method can test %$tail to discover if there is an existing, non-empty declaration with the same name(s).</p> <p>The method has no return value. However, the method can alter the contents of %$value. Upon return, the parameters in %$value become the actual contents of the declaration block.</p> <p>If the declaration is invalid, throws a <b>Config::Scoped::Error::Validate::Declaration</b> exception.</p> </dd> 
<dt><b>$cs</b><b>-&gt;permissions_validate(file =&gt; </b><b>$file</b><b>, handle =&gt; </b><b>$handle</b><b>)</b></dt> 
<dd>Called for the config file, each included file, and each retrieved cache file. One of <b>$file</b><b></b> or <b></b><b>$handle</b><b></b> must be non-null. <p>Throws a <b>Config::Scoped::Error::Validate::Permissions</b> exception if the file is not safe to read.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>Error</b></li> <li><b>Safe</b></li> <li><b>Config::Scoped::Error</b></li> <li><b>Parse::RecDescent</b></li> <li>&quot;Quote and Quote-like Operators&quot; in perlop</li>
</ul> <h2>TODO</h2>
<dl> 
<dt>Tests</dt> 
<dd>Still more tests needed.</dd>
</dl> <h2>BUGS</h2>
<p>If you find parser bugs, please send the stripped down config file and additional version information to the author.</p> <h2>CREDITS</h2>
<p>POD by Steven W. McDougall &lt;swmcd@world.std.com&gt;</p> <h2>AUTHOR</h2>
<p>Karl Gaissmaier &lt;karl.gaissmaier at uni-ulm.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004-2012 by Karl Gaissmaier</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
