---
title: "Config::Model::ValueComputer(3)"
name: "config-model-valuecomputer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-valuecomputer/"
description: "Config::Model::ValueComputer – Provides configuration value computation"
---

<p>Config::Model::ValueComputer – Provides configuration value computation</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
       av =&gt; {
           type =&gt; 'leaf',
           value_type =&gt; 'integer',
       },
       bv =&gt; '*av',
       compute_int =&gt; {
               type =&gt; 'leaf',
               value_type =&gt; 'integer',
               compute    =&gt; {
                   formula   =&gt; '$a + $b',
                   variables =&gt; { a =&gt; '- av', b =&gt; '- bv'}
               },
       },
    ],
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put data
 $root-&gt;load( steps =&gt; 'av=33 bv=9' );
 print "Computed value is ",$root-&gt;grab_value('compute_int'),"\n";
 # Computed value is 42</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to compute a configuration value. This computation uses a formula and some other configuration values from the configuration tree.</p>
<p>The computed value can be overridden, in other words, the computed value can be used as a default value.</p> <h2>Computed value declaration</h2>
<p>A computed value must be declared in a 'leaf' element. The leaf element must have a &quot;compute&quot; argument pointing to a hash ref.</p>
<p>This array ref contains:</p>
<ul> <li>A string formula that use variables and replace function.</li> <li>A set of variable and their relative location in the tree (using the notation explained in grab method</li> <li>An optional set of replace rules.</li> <li>An optional parameter to force a Perl eval of a string.</li>
</ul>
<p><b>Note</b>: A variable must point to a valid location in the configuration tree. Even when &amp;index() or &quot;$replace{}&quot; is used. After substitution of these functions, the string is used as a path (See grab) starting from the computed value. Hence the path must begin with &quot;!&quot; to go back to root node, or &quot;-&quot; to go up a level.</p> <h3>Compute formula</h3>
<p>The first element of the &quot;compute&quot; array ref must be a string that contains the computation algorithm (i.e. a formula for arithmetic computation for integer values or a string template for string values).</p>
<p>This string or formula should contain variables (like $foo or $bar). Note that these variables are not interpolated by Perl.</p>
<p>For instance:</p>

<pre>  'My cat has $nb legs'
  '$m * $c**2'
</pre>
<p>This string or formula may also contain:</p>
<ul> <li>The index value of the current object : &amp;index or &amp;index().</li> <li>The index value of a parent object: &amp;index(-). Ancestor index value can be retrieved with &amp;index(-2) or &amp;index(-3) or &quot;&amp;index(- -)&quot; or &quot;&amp;index(- - -)&quot;</li> <li>The element name of the current object: &amp;element or &amp;element().</li> <li>The element name of a parent object: &amp;element(-). Likewise, ancestor element name can be retrieved with &amp;element(-2) or &amp;element(-3).</li> <li>The full location (path) of the current object: &amp;location or &amp;location().</li>
</ul>
<p>For instance, you could have this template string:</p>

<pre>   'my element is &amp;element, my index is &amp;index' .
    'upper element is &amp;element(-), upper index is &amp;index(-)',
</pre>
<p>If you need to perform more complex operations than substitution, like extraction with regular expressions, you can force an eval done by Perl with &quot;use_eval =&gt; 1&quot;. In this case, the result of the eval is used as the computed value.</p>
<p>For instance:</p>

<pre>  # extract host from url
  compute =&gt; {
      formula =&gt; '$old =~ m!http://[\w\.]+(?::\d+)?(/.*)!; $1 ;',
      variables =&gt; { old =&gt; '- url' } ,
          use_eval =&gt; 1 ,
  },
  # capitalize
  compute =&gt; {
      formula =&gt; 'uc($old)',
          variables =&gt; { old =&gt; '- small_caps' } ,
          use_eval =&gt; 1
  }
</pre> <h3>Compute variables</h3>
<p>Compute variables are a set of &quot;key =&gt; value&quot; pairs that define the variables used in the specified formula. The key is a variable name used in the string that represents the formula. The value is a string that is used to get the correct Value object.</p>
<p>In this numeric example, &quot;result&quot; default value is &quot;av + bv&quot;:</p>

<pre> element =&gt; [
    av =&gt; {
        type =&gt; 'leaf',
        value_type =&gt; 'integer'
    },
    bv =&gt; {
        type =&gt; 'leaf',
        value_type =&gt; 'integer'
    },
    result =&gt; {
        type =&gt; 'leaf',
        value_type =&gt; 'integer',
        compute =&gt; {
            formula =&gt; '$a + $b' ,
            variables =&gt; { a =&gt; '- av', b =&gt; '- bv' },
        }
    }
 ]
</pre>
<p>In this string example, the default value of the &quot;Comp&quot; element is actually a string made of &quot;&quot;macro is &quot;&quot; and the value of the &quot;&quot;macro&quot;&quot; element of the object located 2 nodes above:</p>

<pre> comp =&gt; {
    type =&gt; 'leaf',
    value_type =&gt; 'string',
    compute =&gt; {
        formula =&gt; '&quot;macro is $m&quot;' ,
        variables =&gt; { m =&gt; '- - macro' }
    }
 }
</pre> <h3>Compute replace</h3>
<p>Sometime, using the value of a tree leaf is not enough and you need to substitute a replacement for any value you can get. This replacement can be done using a hash like notation within the formula using the %replace hash.</p>
<p>For instance, if you want to display a summary of a config, you can do :</p>

<pre> compute_with_replace =&gt; {
     formula =&gt; '$replace{$who} is the $replace{$what} of $replace{$country}',
     variables =&gt; {
         who   =&gt; '! who' ,
         what  =&gt; '! what' ,
         country =&gt; '- country',
     },
     replace =&gt; {
         chief =&gt; 'president',
         America =&gt; 'USA'
     }
 }
</pre> <h3>Complex formula</h3>
<p>&amp;index, &amp;element, and replace can be combined. But the argument of &amp;element or &amp;index can only be a value object specification (I.e. something like '&quot;- - foo&quot;'), it cannot be a value replacement of another &amp;element or &amp;index.</p>
<p>I.e. &amp;element($foo) is ok, but &quot;&amp;element(&amp;index($foo))&quot; is not allowed.</p> <h3>computed variable</h3>
<p>Compute variables can themselves be computed :</p>

<pre> compute =&gt; {
    formula =&gt; 'get_element is $replace{$s}, indirect value is \'$v\'',
    variables =&gt; {
        s =&gt; '! $where',
        where =&gt; '! where_is_element',
        v =&gt; '! $replace{$s}',
    }
    replace =&gt; {
        m_value_element =&gt; 'm_value',
        compute_element =&gt; 'compute'
    }
 }
</pre>
<p>Be sure not to specify a loop when doing recursive computation.</p>
<p>The function &amp;index &amp;element and &amp;location are also allowed.</p> <h3>compute override</h3>
<p>In some case, a computed value must be interpreted as a default value and the user must be able to override this computed default value. In this case, you must use &quot;allow_override =&gt; 1&quot; with the compute parameter:</p>

<pre> computed_value_with_override =&gt; {
    type =&gt; 'leaf',
    value_type =&gt; 'string',
    compute =&gt; {
        formula =&gt; '&quot;macro is $m&quot;' ,
        variables =&gt; { m =&gt; '- - macro' } ,
        allow_override =&gt; 1,
    }
 }
</pre>
<p>This computed default value is written to the configuration file.</p>
<p>This default value may be already known by the application so the computed value should <b>not</b> be written to the configuration file. The computed value is interesting because it can be shown to the user. In this case, use the &quot;use_as_upstream_default&quot; parameter:</p>

<pre> compute_known_upstream =&gt; {
    type =&gt; 'leaf',
    value_type =&gt; 'string',
    compute =&gt; {
        formula =&gt; '&quot;macro is $m&quot;' ,
        variables =&gt; { m =&gt; '- - macro' } ,
        use_as_upstream_default =&gt; 1,
    }
 }
</pre>
<p>&quot;use_as_upstream_default&quot; implies &quot;allow_override&quot;.</p> <h3>Undefined variables</h3>
<p>You may need to compute value where one of the variables (i.e. other configuration parameter) is undefined. By default, any formula yields an undefined value if one variable is undefined.</p>
<p>You may change this behavior with &quot;undef_is&quot; parameter. With this parameter, you can specify a &quot;fallback&quot; value that is used in your formula instead of an undefined variable.</p>
<p>The most useful fallback values are:</p>

<pre> undef_is =&gt; &quot;''&quot;, # for string values
 undef_is =&gt; 0   , # for integers, boolean values
</pre>
<p>Example:</p>

<pre> Source =&gt; {
    type =&gt; 'leaf',
    value_type   =&gt; 'string',
    mandatory    =&gt; 1,
    migrate_from =&gt; {
        use_eval  =&gt; 1,
        formula   =&gt; '$old || $older ;',
        undef_is =&gt; &quot;''&quot;,
        variables =&gt; {
            older =&gt; '- Original-Source-Location',
            old   =&gt; '- Upstream-Source'
        }
    },
 },
 [qw/Upstream-Source Original-Source-Location/] =&gt; {
    value_type =&gt; 'string',
    status     =&gt; 'deprecated',
    type       =&gt; 'leaf'
 }
</pre> <h2>Examples</h2> <h3>String substitution</h3>
<pre> sav =&gt; {
     type       =&gt; 'leaf',
     value_type =&gt; 'string',
   },
 sbv =&gt; '*sav',
 compute_string =&gt; {
     type       =&gt; 'leaf',
     value_type =&gt; 'string',
     compute    =&gt; {
         formula   =&gt; 'meet $a and $b',
         variables =&gt; { '- sav', b =&gt; '- sbv' }
     },
 },
</pre> <h3>Computation with on-the-fly replacement</h3>
<pre> compute_with_replace =&gt; {
     type       =&gt; 'leaf',
     value_type =&gt; 'string',
     compute    =&gt; {
         formula =&gt;
           '$replace{$who} is the $replace{$what} of $replace{$country}',
         variables =&gt; {
             who     =&gt; '! who',
             what    =&gt; '! what',
             country =&gt; '- country',
         },
         replace =&gt; {
             chief   =&gt; 'president',
             America =&gt; 'USA'
         },
     },
   },
</pre> <h3>Extract data from a value using a Perl regexp</h3>
<p>Extract the host name from an URL:</p>

<pre> url =&gt; {
     type       =&gt; 'leaf',
     value_type =&gt; 'uniline'
 },
 extract_host_from_url =&gt; {
     type       =&gt; 'leaf',
     value_type =&gt; 'uniline',
     compute    =&gt; {
         formula   =&gt; '$old =~ m!http://([\w\.]+)!; $1 ;',
         variables =&gt; { old =&gt; '- url' },
         use_eval  =&gt; 1,
     },
 },
</pre> <h3>copy hash example</h3>
<p>Copying a hash may not be useful, but the using &amp;index() in a variable can be. Here's an example where the hashes contain leaves.</p>
<p>The model is set up so that the content of &quot;copy_from&quot; is copied into &quot;copy_to&quot; hash:</p>

<pre>        copy_from =&gt; {
            'type' =&gt; 'hash',
            'index_type' =&gt; 'string',
            'cargo' =&gt; {
                'config_class_name' =&gt; 'From',
                'type' =&gt; 'node'
            },
        },
        copy_to =&gt; {
            'type' =&gt; 'hash',
            'index_type' =&gt; 'string',
            'cargo' =&gt; {
                'type' =&gt; 'leaf',
                'value_type' =&gt; 'uniline',
                'compute' =&gt; {
                    'formula' =&gt; '$copied',
                    'variables' =&gt; {
                        'copied' =&gt; '- copy_from:&amp;index()'
                    }
                },
            },
        },
</pre>
<p>Hash copy is also possible when the hash contains node. Here's an example where the data to be copied is stored within a node. The main class has 2 hash elements:</p>

<pre>        copy_from =&gt; {
            'type' =&gt; 'hash',
            'index_type' =&gt; 'string',
            'cargo' =&gt; {
                'config_class_name' =&gt; 'From',
                'type' =&gt; 'node'
            },
        },
        copy_to =&gt; {
            'type' =&gt; 'hash',
            'index_type' =&gt; 'string',
            'cargo' =&gt; {
                'config_class_name' =&gt; 'To',
                'type' =&gt; 'node'
            },
        },
</pre>
<p>The Class to copy from is quite short:</p>

<pre>    'name' =&gt; 'From',
    'element' =&gt; [
        name =&gt;  {
            'type' =&gt; 'leaf',
            'value_type' =&gt; 'uniline',
        }
    ]
</pre>
<p>Here the class to copy to:</p>

<pre>    'name' =&gt; 'To',
    'element' =&gt; [
        name =&gt;  {
            'type' =&gt; 'leaf',
            'value_type' =&gt; 'uniline',
            'compute' =&gt; {
                'formula' =&gt; '$copied',
                'variables' =&gt; {
                    'copied' =&gt; '! copy_from:&amp;index(-) name'
                }
            },
        }
    ]
</pre> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
