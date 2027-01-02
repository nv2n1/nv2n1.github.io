---
title: "Config::Model::Value(3)"
name: "config-model-value"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-value/"
description: "Config::Model::Value – Strongly typed configuration value"
---

<p>Config::Model::Value – Strongly typed configuration value</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        foo =&gt; {
            type           =&gt; 'leaf',
            value_type =&gt; 'string',
            description =&gt; 'foobar',
        },
        bar =&gt; '*foo',
        country =&gt; {
            type =&gt;               'leaf',
            value_type =&gt; 'enum',
            choice =&gt;      [qw/France US/],
            description =&gt; 'big countries',
        }
    ]
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put data
 $root-&gt;load( steps =&gt; 'foo=FOO country=US' );
 print $root-&gt;report ;
 #  foo = FOO
 #                DESCRIPTION: foobar
 #
 #  country = US
 #                DESCRIPTION: big countries</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to specify configuration value with the following properties:</p>
<ul> <li>Strongly typed scalar: the value can either be an enumerated type, a boolean, a number, an integer or a string</li> <li>default parameter: a value can have a default value specified during the construction. This default value is written in the target configuration file. (&quot;default&quot; parameter)</li> <li>upstream default parameter: specifies a default value that is used by the application when no information is provided in the configuration file. This upstream_default value is not written in the configuration files. Only the &quot;fetch_standard&quot; method returns the builtin value. This parameter was previously referred as &quot;built_in&quot; value. This may be used for audit purpose. (&quot;upstream_default&quot; parameter)</li> <li>mandatory value: reading a mandatory value raises an exception if the value is not specified (i.e is &quot;undef&quot; or empty string) and has no default value.</li> <li>dynamic change of property: A slave value can be registered to another master value so that the properties of the slave value can change according to the value of the master value. For instance, paper size value can be 'letter' for country 'US' and 'A4' for country 'France'.</li> <li>A reference to the Id of a hash of list element. In other word, the value is an enumerated type where the possible values (choice) is defined by the existing keys of a has element somewhere in the tree. See &quot;Value Reference&quot;.</li> <li>update from an external file: a value can be extracted from an external file.</li>
</ul> <h2>Default values</h2>
<p>There are several kind of default values. They depend on where these values are defined (or found).</p>
<p>From the lowest default level to the &quot;highest&quot;:</p>
<ul> <li>&quot;upstream_default&quot;: The value is known in the application, but is not written in the configuration file.</li> <li>&quot;layered&quot;: The value is known by the application through another mean (e.g. an included configuration file), but is not written in the configuration file.</li> <li>&quot;default&quot;: The value is known by the model, but not by the application. This value must be written in the configuration file.</li> <li>&quot;computed&quot;: The value is computed from other configuration elements. This value must be written in the configuration file.</li> <li>&quot;preset&quot;: The value is not known by the model or by the application. But it can be found by an automatic program and stored while the configuration Config::Model::Instance is in preset mode</li>
</ul>
<p>Then there is the value entered by the user. This overrides all kind of &quot;default&quot; value.</p>
<p>The fetch_standard function returns the &quot;highest&quot; level of default value, but does not return a custom value, i.e. a value entered by the user.</p> <h2>Constructor</h2>
<p>Value object should not be created directly.</p> <h2>Value model declaration</h2>
<p>A leaf element must be declared with the following parameters:</p>
<dl> 
<dt>value_type</dt> 
<dd>Either &quot;boolean&quot;, &quot;enum&quot;, &quot;integer&quot;, &quot;number&quot;, &quot;uniline&quot;, &quot;string&quot;, &quot;file&quot;, &quot;dir&quot;. Mandatory. See &quot;Value types&quot;.</dd> 
<dt>default</dt> 
<dd>Specify the default value (optional)</dd> 
<dt>upstream_default</dt> 
<dd>Specify a built in default value (optional). I.e a value known by the application which does not need to be written in the configuration file.</dd> 
<dt>write_as</dt> 
<dd>Array ref. Reserved for boolean value. Specify how to write a boolean value. Default is &quot;[0,1]&quot; which may not be the most readable. &quot;write_as&quot; can be specified as &quot;['false','true']&quot; or &quot;['no','yes']&quot;.</dd> 
<dt>compute</dt> 
<dd>Computes a value according to a formula and other values. By default a computed value cannot be set. See Config::Model::ValueComputer for computed value declaration.</dd> 
<dt>migrate_from</dt> 
<dd>This is a special parameter to cater for smooth configuration upgrade. This parameter can be used to copy the value of a deprecated parameter to its replacement. See &quot;Upgrade&quot; for details.</dd> 
<dt>convert =&gt; [uc | lc ]</dt> 
<dd>When stored, the value is converted to uppercase (uc) or lowercase (lc).</dd> 
<dt>min</dt> 
<dd>Specify the minimum value (optional, only for integer, number)</dd> 
<dt>max</dt> 
<dd>Specify the maximum value (optional, only for integer, number)</dd> 
<dt>mandatory</dt> 
<dd>Set to 1 if the configuration value <b>must</b> be set by the configuration user (default: 0)</dd> 
<dt>choice</dt> 
<dd>Array ref of the possible value of an enum. Example :  <pre> choice =&gt; [ qw/foo bar/]
    </pre> </dd> 
<dt>match</dt> 
<dd>Perl regular expression. The value is matched with the regex to assert its validity. Example &quot;match =&gt; '^foo'&quot; means that the parameter value must begin with &quot;foo&quot;. Valid only for &quot;string&quot; or &quot;uniline&quot; values.</dd> 
<dt>warn_if_match</dt> 
<dd>Hash ref. Keys are made of Perl regular expression. The value can specify a warning message (leave empty or undefined for a default warning message) and instructions to fix the value. A warning is issued when the value matches the passed regular expression. Valid only for &quot;string&quot; or &quot;uniline&quot; values. The fix instructions is evaluated when apply_fixes is called. $_ contains the value to fix. $_ is stored as the new value once the instructions are done. $self contains the value object. Use with care. <p>In the example below, any value matching 'foo' is converted in uppercase:</p>  <pre> warn_if_match =&gt; {
   'foo' =&gt; {
        fix =&gt; 'uc;',
        msg =&gt;  'value $_ contains foo'
   },
   'BAR' =&gt; {
        fix =&gt;'lc;',
        msg =&gt;  'value $_ contains BAR'
   }
 },
    </pre> <p>The tests are done in alphabetical order. In the example above, &quot;BAR&quot; test is done before &quot;foo&quot; test.</p> <p>$_ is substituted with the bad value when the message is generated. $std_value is substituted with the standard value (i.e the preset, computed or default value).</p> </dd> 
<dt>warn_unless_match</dt> 
<dd>Hash ref like above. A warning is issued when the value does not match the passed regular expression. Valid only for &quot;string&quot; or &quot;uniline&quot; values.</dd> 
<dt>warn</dt> 
<dd>String. Issue a warning to user with the specified string any time a value is set or read.</dd> 
<dt>warn_if</dt> 
<dd>A bit like &quot;warn_if_match&quot;. The hash key is not a regexp but a label to help users. The hash ref contains some Perl code that is evaluated to perform the test. A warning is issued if the given code returns true. <p>$_ contains the value to check. $self contains the &quot;Config::Model::Value&quot; object (use with care).</p> <p>The example below warns if value contains a number:</p>  <pre> warn_if =&gt; {
    warn_test =&gt; {
        code =&gt; 'defined $_ &amp;&amp; /\d/;',
        msg  =&gt; 'value $_ should not have numbers',
        fix  =&gt; 's/\d//g;'
    }
 },
    </pre> <p>Hash key is used in warning message when &quot;msg&quot; is not set:</p>  <pre> warn_if =&gt; {
   'should begin with foo' =&gt; {
        code =&gt; 'defined &amp;&amp; /^foo/'
   }
 }
    </pre> <p>Any operation or check on file must be done with &quot;file&quot; sub (otherwise tests will break). This sub returns a Path::Tiny object that can be used to perform checks. For instance:</p>  <pre>  warn_if =&gt; {
     warn_test =&gt; {
         code =&gt; 'not file($_)-&gt;exists',
         msg  =&gt; 'file $_ should exist'
     }
    </pre> </dd> 
<dt>warn_unless</dt> 
<dd>Like &quot;warn_if&quot;, but issue a warning when the given &quot;code&quot; returns false. <p>The example below warns unless the value points to an existing directory:</p>  <pre> warn_unless =&gt; {
     'missing dir' =&gt; {
          code =&gt; '-d',
          fix =&gt; &quot;system(mkdir $_);&quot; }
 }
    </pre> </dd> 
<dt>assert</dt> 
<dd>Like &quot;warn_if&quot;. Except that returned value triggers an error when the given code returns false:  <pre> assert =&gt; {
    test_nb =&gt; {
        code =&gt; 'defined $_ &amp;&amp; /\d/;',
        msg  =&gt; 'should not have numbers',
        fix  =&gt; 's/\d//g;'
    }
 },
    </pre> <p>hash key can also be used to generate error message when &quot;msg&quot; parameter is not set.</p> </dd> 
<dt>grammar</dt> 
<dd>Setup a Parse::RecDescent grammar to perform validation. <p>If the grammar does not start with a &quot;check&quot; rule (i.e does not start with &quot;check: &quot;), the first line of the grammar is modified to add &quot;check&quot; rule and this rules is set up so the entire value must match the passed grammar.</p> <p>I.e. the grammar:</p>  <pre> token (oper token)(s?)
 oper: 'and' | 'or'
 token: 'Apache' | 'CC-BY' | 'Perl'
    </pre> <p>is changed to</p>  <pre> check: token (oper token)(s?) /^\Z/ {$return = 1;}
 oper: 'and' | 'or'
 token: 'Apache' | 'CC-BY' | 'Perl'
    </pre> <p>The rule is called with Value object and a string reference. So, in the actions you may need to define, you can call the value object as $arg[0], store error message in &quot;${$arg[1]}}&quot; and store warnings in &quot;${$arg[2]}}&quot;.</p> </dd> 
<dt>replace</dt> 
<dd>Hash ref. Used for enum to substitute one value with another. This parameter must be used to enable user to upgrade a configuration with obsolete values. For instance, if the value &quot;foo&quot; is obsolete and replaced by &quot;foo_better&quot;, you must declare:  <pre> replace =&gt; { foo =&gt; 'foo_better' }
    </pre> <p>The hash key can also be a regular expression for wider range replacement. The regexp must match the whole value:</p>  <pre> replace =&gt; ( 'foo.*' =&gt; 'better_foo' }
    </pre> <p>In this case, a value is replaced by &quot;better_foo&quot; when the &quot;/^foo.*$/&quot; regexp matches.</p> </dd> 
<dt>replace_follow</dt> 
<dd>Path specifying a hash of value element in the configuration tree. The hash if used in a way similar to the &quot;replace&quot; parameter. In this case, the replacement is not coded in the model but specified by the configuration.</dd> 
<dt>refer_to</dt> 
<dd>Specify a path to an id element used as a reference. See Value Reference for details.</dd> 
<dt>computed_refer_to</dt> 
<dd>Specify a path to an id element used as a computed reference. See &quot;Value Reference&quot; for details.</dd> 
<dt>warp</dt> 
<dd>See section below: &quot;Warp: dynamic value configuration&quot;.</dd> 
<dt>help</dt> 
<dd>You may provide detailed description on possible values with a hash ref. Example: <p>help =&gt; { oui =&gt; &quot;French for 'yes'&quot;, non =&gt; &quot;French for 'no'&quot;}</p> <p>The key of help is used as a regular expression to find the help text applicable to a value. These regexp are tried from the longest to the shortest and are matched from the beginning of the string. The key &quot;&quot;.&quot;&quot; or &quot;&quot;.*&quot;&quot; are fallback used last.</p> <p>For instance:</p>  <pre> help =&gt; {
   'foobar' =&gt; 'help for values matching /^foobar/',
   'foo' =&gt; 'help for values matching /^foo/ but not /^foobar/ (used above)',
   '.' =&gt; 'help for all other values'
 }
    </pre> </dd> 
<dt>update</dt> 
<dd>See &quot;update&quot;</dd>
</dl> <h3>Value types</h3>
<p>This modules can check several value types:</p>
<dl> 
<dt>&quot;boolean&quot;</dt> 
<dd>Accepts values 1 or 0, &quot;yes&quot; or &quot;no&quot;, &quot;true&quot; or &quot;false&quot;, and empty string. The value read back is always 1 or 0.</dd> 
<dt>&quot;enum&quot;</dt> 
<dd>Enum choices must be specified by the &quot;choice&quot; parameter.</dd> 
<dt>&quot;integer&quot;</dt> 
<dd>Enable positive or negative integer</dd> 
<dt>&quot;number&quot;</dt> 
<dd>The value can be a decimal number</dd> 
<dt>&quot;uniline&quot;</dt> 
<dd>A one line string. I.e without &quot;\n&quot; in it.</dd> 
<dt>&quot;string&quot;</dt> 
<dd>Actually, no check is performed with this type.</dd> 
<dt>&quot;reference&quot;</dt> 
<dd>Like an &quot;enum&quot; where the possible values (aka choice) is defined by another location if the configuration tree. See &quot;Value Reference&quot;.</dd> 
<dt>&quot;file&quot;</dt> 
<dd>A file name or path. A warning is issued if the file does not exists (or is a directory)</dd> 
<dt>&quot;dir&quot;</dt> 
<dd>A directory name or path. A warning is issued if the directory does not exists (or is a plain file)</dd>
</dl> <h3>update</h3>
<p>Specify how the value can be updated from an external file. User must specify, the file type (ini, yaml, json or toml), the file path (absolute or relative to where the program is run), and the sub path to get the data. Several files can be tried.</p>
<p>For instance, the value of &quot;repository&quot; element below is loaded from &quot;package.json&quot; using &quot;repository&quot; and &quot;url&quot; keys:</p>

<pre>  element =&gt; [
    repository =&gt; {
      type =&gt; 'leaf',
      value_type =&gt; 'unline',
      update =&gt; [
        {
          type =&gt; 'json',
          file =&gt; &quot;package.json&quot;,
          subpath =&gt; &quot;repository.url&quot;
        }
      ]
    }
  ]
</pre>
<p>Here's an example to try 2 files:</p>

<pre>  update =&gt; [ {
    type =&gt; 'json',
    file =&gt; 'META.json',
    subpath =&gt; 'resources.repository.url'
  } , {
    type =&gt; 'ini',
    file =&gt; 'dist.ini',
    subpath =&gt; 'MetaResources.repository\.url'
  }]
</pre>
<p>Note the &quot;\.&quot; to allow a sub path element with an embedded dot.</p>
<p>Note that value are updated when &quot;update_from_file&quot; method is called. This is the case when running a &quot;cme udpate&quot; command (See App::Cme::Command::update for details)</p> <h2>Warp: dynamic value configuration</h2>
<p>The Warp functionality enable a &quot;Value&quot; object to change its properties (i.e. default value or its type) dynamically according to the value of another &quot;Value&quot; object located elsewhere in the configuration tree. (See Config::Model::Warper for an explanation on warp mechanism).</p>
<p>For instance if you declare 2 &quot;Value&quot; element this way:</p>

<pre> $model -&gt;create_config_class (
     name =&gt; &quot;TV_config_class&quot;,
     element =&gt; [
         country =&gt; {
             type =&gt; 'leaf',
             value_type =&gt; 'enum',
             choice =&gt; [qw/US Europe Japan/]
         } ,
         tv_standard =&gt; { # this example is getting old...
             type =&gt; 'leaf',
             value_type =&gt; 'enum',
             choice =&gt; [ qw/PAL NTSC SECAM/ ]
             warp =&gt; {
                 follow =&gt; {
                     # this points to the warp master
                     c =&gt; '- country'
                 },
                 rules =&gt; [
                      {
                          when =&gt; '$c eq &quot;US&quot;',
                          apply =&gt; { default =&gt; 'NTSC' }
                      },
                      {
                          when =&gt; '$c eq &quot;France&quot;',
                          apply =&gt; { default =&gt; 'SECAM' }
                      },
                      {
                          when =&gt; '$c eq &quot;Japan&quot;',
                          apply =&gt; { default =&gt; 'NTSC' }
                      },
                      {
                          when =&gt; '$c eq &quot;Europe&quot;',
                          apply =&gt; { default =&gt; 'PAL' }
                      },
                 ]
             }
         }
     ]
 );
</pre>
<p>Setting &quot;country&quot; element to &quot;US&quot; means that &quot;tv_standard&quot; has a default value set to &quot;NTSC&quot; by the warp mechanism.</p>
<p>Likewise, the warp mechanism enables you to dynamically change the possible values of an enum element:</p>

<pre> state =&gt; {
     type =&gt; 'leaf',
     value_type =&gt; 'enum', # example is admittedly silly
     warp =&gt; {
         follow =&gt; {
             c =&gt; '- country'
         },
         rules =&gt; [
             {
                  when =&gt; '$c eq &quot;US&quot;',
                  apply =&gt; { choice =&gt; ['Kansas', 'Texas' ] }
             },
             {
                  when =&gt; '$c eq &quot;Europe&quot;',
                  apply =&gt; { choice =&gt; ['France', 'Spain' ] }
             },
             {
                  when =&gt; '$c eq &quot;Japan&quot;',
                  apply =&gt; { choice =&gt; ['Honshu', 'Hokkaido' ] }
             }
         ]
     }
 }
</pre> <h3>Cascaded warping</h3>
<p>Warping value can be cascaded: &quot;A&quot; can be warped by &quot;B&quot; which can be warped by &quot;C&quot;. But this feature should be avoided since it can lead to a model very hard to debug. Bear in mind that:</p>
<ul> <li>Warp loops are not detected and end up in &quot;deep recursion subroutine&quot; failures.</li> <li>avoid &quot;diamond&quot; shaped warp dependencies: the results depends on the order of the warp algorithm which can be unpredictable in this case</li> <li>The keys declared in the warp rules (&quot;US&quot;, &quot;Europe&quot; and &quot;Japan&quot; in the example above) cannot be checked at start time against the warp master &quot;Value&quot;. So a wrong warp rule key is silently ignored during start up and fails at run time.</li>
</ul> <h2>Value Reference</h2>
<p>To set up an enumerated value where the possible choice depends on the key of a Config::Model::AnyId object, you must:</p>
<ul> <li>Set &quot;value_type&quot; to &quot;reference&quot;.</li> <li>Specify the &quot;refer_to&quot; or &quot;computed_refer_to&quot; parameter. See refer_to parameter.</li>
</ul>
<p>In this case, a &quot;IdElementReference&quot; object is created to handle the relation between this value object and the referred Id. See Config::Model::IdElementReference for details.</p> <h2>Introspection methods</h2>
<p>The following methods returns the current value of the parameter of the value object (as declared in the model unless they were warped):</p>
<dl> 
<dt>min</dt> 
 
<dt>max</dt> 
 
<dt>mandatory</dt> 
 
<dt>choice</dt> 
 
<dt>convert</dt> 
 
<dt>value_type</dt> 
 
<dt>default</dt> 
 
<dt>upstream_default</dt> 
 
<dt>index_value</dt> 
 
<dt>element_name</dt> 

</dl> <h3>name</h3>
<p>Returns the object name.</p> <h3>get_type</h3>
<p>Returns &quot;leaf&quot;.</p> <h3>can_store</h3>
<p>Returns true if the value object can be assigned to. Return 0 for a read-only value (i.e. a computed value with no override allowed).</p> <h3>get_choice</h3>
<p>Query legal values (only for enum types). Return an array (possibly empty).</p> <h3>get_help</h3>
<p>With a parameter, returns the help string applicable to the passed value or undef.</p>
<p>Without parameter returns a hash ref that contains all the help strings.</p> <h3>get_info</h3>
<p>Returns a list of information related to the value, like value type, default value. This should be used to provide some debug information to the user.</p>
<p>For instance, &quot;$val-&quot;get-info&gt; may return:</p>

<pre> [ 'type: string', 'mandatory: yes' ]
</pre> <h3>error_msg</h3>
<p>Returns the error messages of this object (if any)</p> <h3>warning_msg</h3>
<p>Returns warning concerning this value. Returns a list in list context and a string in scalar context.</p> <h3>check_value</h3>
<p>Parameters: &quot;( value )&quot;</p>
<p>Check the consistency of the value.</p>
<p>&quot;check_value&quot; also accepts named parameters:</p>
<dl> 
<dt>value</dt> 
 
<dt>quiet</dt> 
<dd>When non null, check does not try to get extra information from the tree. This is required in some cases to avoid loops in check, get_info, get_warp_info, re-check ...</dd>
</dl>
<p>In scalar context, return 0 or 1.</p>
<p>In array context, return an empty array when no error was found. In case of errors, returns an array of error strings that should be shown to the user.</p> <h3>has_fixes</h3>
<p>Returns the number of fixes that can be applied to the current value.</p> <h3>apply_fixes</h3>
<p>Applies the fixes to suppress the current warnings.</p> <h3>check</h3>
<p>Parameters: &quot;( [ value =&gt; foo ] )&quot;</p>
<p>Like &quot;check_value&quot;.</p>
<p>Also displays warnings on STDOUT unless &quot;silent&quot; parameter is set to 1. In this case,user is expected to retrieve them with &quot;warning_msg&quot;.</p>
<p>Without &quot;value&quot; argument, this method checks the value currently stored.</p> <h3>is_bad_mode</h3>
<p>Accept a mode parameter. This function checks if the mode is accepted by &quot;fetch&quot; method. Returns an error message if not. For instance:</p>

<pre> if (my $err = $val-&gt;is_bad_mode('foo')) {
    croak &quot;my_function: $err&quot;;
 }
</pre>
<p>This method is intented as a helper to avoid duplicating the list of accepted modes for functions that want to wrap fetch methods (like Config::Model::Dumper or Config::Model::DumpAsData)</p> <h2>Information management</h2> <h3>store</h3>
<p>Parameters: &quot;( $value )&quot; or &quot;(value =&gt; ...,	check =&gt; yes|no|skip , silent =&gt; 0|1 )&quot;</p>
<p>Store value in leaf element. &quot;check&quot; parameter can be used to skip validation check (default is 'yes'). &quot;silent&quot; can be used to suppress warnings.</p>
<p>Optional &quot;callback&quot; is now deprecated.</p> <h3>clear</h3>
<p>Clear the stored value. Further read returns the default value (which can be a computed or migrated value), or &quot;undef&quot;.</p>
<p>Parameters: &quot;( check =&gt; yes|no|skip , silent =&gt; 0|1 )&quot;</p>
<p>&quot;check&quot; parameter can be used to skip validation check (default is 'yes') for mandatory values. &quot;silent&quot; can be used to suppress warnings.</p> <h3>load_data</h3>
<p>Parameters: &quot;( $value )&quot;</p>
<p>Called with the same parameters are &quot;store&quot; method.</p>
<p>Load scalar data. Data is forwarded to &quot;store&quot; after checking that the passed value is not a reference.</p> <h3>fetch_custom</h3>
<p>Returns the stored value if this value is different from a standard setting or built in setting. In other words, returns undef if the stored value is identical to the default value or the computed value or the built in value.</p> <h3>fetch_standard</h3>
<p>Returns the standard value as defined by the configuration model. The standard value can be either a preset value, a layered value, a computed value, a default value or a built-in default value.</p> <h3>has_data</h3>
<p>Return true if the value contains information different from default or upstream default value.</p> <h3>fetch</h3>
<p>Check and fetch value from leaf element. The method can have one parameter (the fetch mode) or several pairs:</p>
<ul> <li><b>mode</b>: Whether to fetch default, custom, etc value. See below for details</li> <li><b>check</b>: Whether to check if the value is valid or not before returning it. Default is 'yes'. Possible value are</li>
</ul> <ul> <li><b>yes</b>: Perform check and raise an exception for bad values</li> <li><b>skip</b>: Perform check and return undef for bad values. A warning is issued when a bad value is skipped. Set &quot;check&quot; to &quot;no&quot; to avoid warnings.</li> <li><b>no</b>: Do not check and return values even if bad</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>silent</b>: When set to 1, warning are not displayed on STDOUT. User is expected to read warnings with warning_msg method.</dd>
</dl>
<p>Depending on &quot;mode&quot; parameter, this method returns either:</p>
<ul> <li><b>empty mode parameter (default)</b>: Value entered by user or default value if the value is different from upstream_default or layered value. Typically this value is written in a configuration file.</li> <li><b>backend</b>: Alias for default mode.</li> <li><b>custom</b>: The value entered by the user (if different from built in, preset, computed or default value)</li> <li><b>user</b>: The value most useful to user: the value that is used by the application.</li> <li><b>preset</b>: The value entered in preset mode</li> <li><b>standard</b>: The preset or computed or default or built in value.</li> <li><b>default</b>: The default value (defined by the configuration model)</li> <li><b>layered</b>: The value found in included files (treated in layered mode: values specified there are handled as upstream default values).</li> <li><b>upstream_default</b>: The upstream_default value. (defined by the configuration model)</li> <li><b>non_upstream_default</b>: The custom or preset or computed or default value. Returns undef if either of this value is identical to the upstream_default value. This feature is useful to reduce data to write in configuration file.</li> <li><b>allow_undef</b>: With this mode, fetch() behaves like in &quot;user&quot; mode, but returns &quot;undef&quot; for mandatory values. Normally, trying to fetch an undefined mandatory value leads to an exception.</li>
</ul> <h3>fetch_summary</h3>
<p>Returns a truncated value when the value is a string or uniline that is too long to be displayed.</p> <h3>user_value</h3>
<p>Returns the value entered by the user. Does not use the default or computed value. Returns undef unless a value was actually stored.</p> <h3>fetch_preset</h3>
<p>Returns the value entered in preset mode. Does not use the default or computed value. Returns undef unless a value was actually stored in preset mode.</p> <h3>clear_preset</h3>
<p>Delete the preset value. (Even out of preset mode). Returns true if other data are still stored in the value (layered or user data). Returns false otherwise.</p> <h3>fetch_layered</h3>
<p>Returns the value entered in layered mode. Does not use the default or computed value. Returns undef unless a value was actually stored in layered mode.</p> <h3>clear_layered</h3>
<p>Delete the layered value. (Even out of layered mode). Returns true if other data are still stored in the value (layered or user data). Returns false otherwise.</p> <h3>get( path =&gt; ..., mode =&gt; ... ,	check =&gt; ... )</h3>
<p>Get a value from a directory like path.</p> <h3>set( path , value )</h3>
<p>Set a value from a directory like path.</p> <h3>update_from_file</h3>
<p>Trigger an update from files specified in &quot;update&quot; configuration parameter. This method is intented to be called by &quot;update&quot; in Config::Model::Instance</p> <h2>Examples</h2> <h3>Number with min and max values</h3>
<pre> bounded_number =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'number',
    min        =&gt; 1,
    max        =&gt; 4,
 },
</pre> <h3>Mandatory value</h3>
<pre> mandatory_string =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'string',
    mandatory  =&gt; 1,
 },
 mandatory_boolean =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'boolean',
    mandatory  =&gt; 1,
 },
</pre> <h3>Enum with help associated with each value</h3>
<p>Note that the help specification is optional.</p>

<pre> enum_with_help =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'enum',
    choice     =&gt; [qw/a b c/],
    help       =&gt; {
        a =&gt; 'a help'
    }
 },
</pre> <h3>Migrate old obsolete enum value</h3>
<p>Legacy values &quot;a1&quot;, &quot;c1&quot; and &quot;foo/.*&quot; are replaced with &quot;a&quot;, &quot;c&quot; and &quot;foo/&quot;.</p>

<pre> with_replace =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'enum',
    choice     =&gt; [qw/a b c/],
    replace    =&gt; {
        a1       =&gt; 'a',
        c1       =&gt; 'c',
        'foo/.*' =&gt; 'foo',
    },
 },
</pre> <h3>Enforce value to match a regexp</h3>
<p>An exception is triggered when the value does not match the &quot;match&quot; regular expression.</p>

<pre> match =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'string',
    match      =&gt; '^foo\d{2}$',
 },
</pre> <h3>Enforce value to match a Parse::RecDescent grammar</h3>
<pre> match_with_parse_recdescent =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'string',
    grammar    =&gt; q{
        token (oper token)(s?)
        oper: 'and' | 'or'
        token: 'Apache' | 'CC-BY' | 'Perl'
    },
 },
</pre> <h3>Issue a warning if a value matches a regexp</h3>
<p>Issue a warning if the string contains upper case letters. Propose a fix that translate all capital letters to lower case.</p>

<pre> warn_if_capital =&gt; {
    type          =&gt; 'leaf',
    value_type    =&gt; 'string',
    warn_if_match =&gt; {
        '/A-Z/' =&gt; {
            fix =&gt; '$_ = lc;'
        }
    },
 },
</pre>
<p>A specific warning can be specified:</p>

<pre> warn_if_capital =&gt; {
    type          =&gt; 'leaf',
    value_type    =&gt; 'string',
    warn_if_match =&gt; {
        '/A-Z/' =&gt; {
            fix  =&gt; '$_ = lc;',
            msg =&gt; 'NO UPPER CASE PLEASE'
        }
    },
 },
</pre> <h3>Issue a warning if a value does NOT match a regexp</h3>
<pre> warn_unless =&gt; {
    type              =&gt; 'leaf',
    value_type        =&gt; 'string',
    warn_unless_match =&gt; {
        foo =&gt; {
            msg =&gt; '',
            fix =&gt; '$_ = &quot;foo&quot;.$_;'
        }
    },
 },
</pre> <h3>Always issue a warning</h3>
<pre> always_warn =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'string',
    warn       =&gt; 'Always warn whenever used',
 },
</pre> <h3>Computed values</h3>
<p>See &quot;Examples&quot; in Config::Model::ValueComputer.</p> <h2>Upgrade</h2>
<p>Upgrade is a special case when the configuration of an application has changed. Some parameters can be removed and replaced by another one. To avoid trouble on the application user side, Config::Model offers a possibility to handle the migration of configuration data through a special declaration in the configuration model.</p>
<p>This declaration must:</p>
<ul> <li>Declare the deprecated parameter with a &quot;status&quot; set to &quot;deprecated&quot;</li> <li>Declare the new parameter with the instructions to load the semantic content from the deprecated parameter. These instructions are declared in the &quot;migrate_from&quot; parameters (which is similar to the &quot;compute&quot; parameter)</li>
</ul>
<p>Here an example where a URL parameter is changed to a set of 2 parameters (host and path):</p>

<pre> 'old_url' =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'uniline',
    status     =&gt; 'deprecated',
 },
 'host' =&gt; {
    type       =&gt; 'leaf',
    value_type =&gt; 'uniline',
    # the formula must end with '$1' so the result of the capture is used
    # as the host value
    migrate_from =&gt; {
        formula   =&gt; '$old =~ m!http://([\w\.]+)!; $1 ;',
        variables =&gt; {
             old =&gt; '- old_url'
        },
        use_eval  =&gt; 1,
    },
 },
 'path' =&gt; {
    type         =&gt; 'leaf',
    value_type   =&gt; 'uniline',
    migrate_from =&gt; {
        formula   =&gt; '$old =~ m!http://[\w\.]+(/.*)!; $1 ;',
        variables =&gt; {
             old =&gt; '- old_url'
        },
        use_eval  =&gt; 1,
    },
 },
</pre> <h2>EXCEPTION HANDLING</h2>
<p>When an error is encountered, this module may throw the following exceptions:</p>
<p>Config::Model::Exception::Model Config::Model::Exception::Formula Config::Model::Exception::WrongValue Config::Model::Exception::WarpError</p>
<p>See Config::Model::Exception for more details.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Node, Config::Model::AnyId, Config::Model::Warper, Config::Model::Exception Config::Model::ValueComputer,</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
