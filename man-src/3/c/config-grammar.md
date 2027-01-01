---
title: "Config::Grammar(3)"
name: "config-grammar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-grammar/"
description: "Config::Grammar – A grammar-based, user-friendly config parser"
---

<p>Config::Grammar – A grammar-based, user-friendly config parser</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Grammar;
 my $args = { encoding =&gt; 'utf8' }; # the second parameter to parse() is optional
 my $parser = Config::Grammar-&gt;new(\%grammar);
 my $cfg = $parser-&gt;parse('app.cfg', $args) or die "ERROR: $parser-&gt;{err}\n";
 my $pod = $parser-&gt;makepod();
 my $ex = $parser-&gt;maketmpl('TOP','SubNode');
 my $minex = $parser-&gt;maketmplmin('TOP','SubNode');</code></pre><h2>DESCRIPTION</h2>
<p>Config::Grammar is a module to parse configuration files. The optional second parameter to the <b>parse()</b> method can be used to specify the file encoding to use for opening the file (see documentation for Perl's use open pragma).</p>
<p>The configuration may consist of multiple-level sections with assignments and tabular data. The parsed data will be returned as a hash containing the whole configuration. Config::Grammar uses a grammar that is supplied upon creation of a Config::Grammar object to parse the configuration file and return helpful error messages in case of syntax errors. Using the <b>makepod</b> method you can generate documentation of the configuration file format.</p>
<p>The <b>maketmpl</b> method can generate a template configuration file. If your grammar contains regexp matches, the template will not be all that helpful as Config::Grammar is not smart enough to give you sensible template data based in regular expressions. The related function <b>maketmplmin</b> generates a minimal configuration template without examples, regexps or comments and thus allows an experienced user to fill in the configuration data more efficiently.</p> <h3>Grammar Definition</h3>
<p>The grammar is a multiple-level hash of hashes, which follows the structure of the configuration. Each section or variable is represented by a hash with the same structure. Each hash contains special keys starting with an underscore such as '_sections', '_vars', '_sub' or '_re' to denote meta data with information about that section or variable. Other keys are used to structure the hash according to the same nesting structure of the configuration itself. The starting hash given as parameter to 'new' contains the &quot;root section&quot;.</p>
<p><i>Special Section Keys</i></p>
<dl> 
<dt>_sections</dt> 
<dd>Array containing the list of sub-sections of this section. Each sub-section must then be represented by a sub-hash in this hash with the same name of the sub-section. <p>The sub-section can also be a regular expression denoted by the syntax '/re/', where re is the regular-expression. In case a regular expression is used, a sub-hash named with the same '/re/' must be included in this hash.</p> </dd> 
<dt>_vars</dt> 
<dd>Array containing the list of variables (assignments) in this section. Analogous to sections, regular expressions can be used.</dd> 
<dt>_mandatory</dt> 
<dd>Array containing the list of mandatory sections and variables.</dd> 
<dt>_inherited</dt> 
<dd>Array containing the list of the variables that should be assigned the same value as in the parent section if nothing is specified here.</dd> 
<dt>_table</dt> 
<dd>Hash containing the table grammar (see Special Table Keys). If not specified, no table is allowed in this section. The grammar of the columns if specified by sub-hashes named with the column number.</dd> 
<dt>_text</dt> 
<dd>Section contains free-form text. Only sections and @includes statements will be interpreted, the rest will be added in the returned hash under '_text' as string. <p><b>_text</b> is a hash reference which can contain a <b>_re</b> and a <b>_re_error</b> key which will be used to scrutanize the text ... if the hash is empty, all text will be accepted.</p> </dd> 
<dt>_order</dt> 
<dd>If defined, a '_order' element will be put in every hash containing the sections with a number that determines the order in which the sections were defined.</dd> 
<dt>_doc</dt> 
<dd>Describes what this section is about</dd> 
<dt>_sub</dt> 
<dd>A function pointer. It is called for every instance of this section, with the real name of the section passed as its first argument. This is probably only useful for the regexp sections. If the function returns a defined value it is assumed that the test was not successful and an error is generated with the returned string as content.</dd>
</dl>
<p><i>Special Variable Keys</i></p>
<dl> 
<dt>_re</dt> 
<dd>Regular expression upon which the value will be checked.</dd> 
<dt>_re_error</dt> 
<dd>String containing the returned error in case the regular expression doesn't match (if not specified, a generic 'syntax error' message will be returned).</dd> 
<dt>_sub</dt> 
<dd>A function pointer. It called for every value, with the value passed as its first argument. If the function returns a defined value it is assumed that the test was not successful and an error is generated with the returned string as content. <p>If the '_varlist' key (see above) is defined in this section, the '_sub' function will also receive an array reference as the second argument. The array contains a list of those variables already defined in the same section. This can be used to enforce the order of the variables.</p> </dd> 
<dt>_default</dt> 
<dd>A default value that will be assigned to the variable if none is specified or inherited.</dd> 
<dt>_doc</dt> 
<dd>Description of the variable.</dd> 
<dt>_example</dt> 
<dd>A one line example for the content of this variable.</dd>
</dl>
<p><i>Special Table Keys</i></p>
<dl> 
<dt>_columns</dt> 
<dd>Number of columns. If not specified, it will not be enforced.</dd> 
<dt>_key</dt> 
<dd>If defined, the specified column number will be used as key in a hash in the returned hash. If not defined, the returned hash will contain a '_table' element with the contents of the table as array. The rows of the tables are stored as arrays.</dd> 
<dt>_sub</dt> 
<dd>they work analog to the description in the previous section.</dd> 
<dt>_doc</dt> 
<dd>describes the content of the column.</dd> 
<dt>_example</dt> 
<dd>example for the content of this column</dd>
</dl>
<p><i>Special Text Keys</i></p>
<dl> 
<dt>_re</dt> 
<dd>Regular expression upon which the text will be checked (everything as a single line).</dd> 
<dt>_re_error</dt> 
<dd>String containing the returned error in case the regular expression doesn't match (if not specified, a generic 'syntax error' message will be returned).</dd> 
<dt>_sub</dt> 
<dd>they work analog to the description in the previous section.</dd> 
<dt>_doc</dt> 
<dd>Ditto.</dd> 
<dt>_example</dt> 
<dd>Potential multi line example for the content of this text section</dd>
</dl> <h3>Configuration Syntax</h3>
<p><i>General Syntax</i></p>
<p>'#' denotes a comment up to the end-of-line, empty lines are allowed and space at the beginning and end of lines is trimmed.</p>
<p>'\' at the end of the line marks a continued line on the next line. A single space will be inserted between the concatenated lines.</p>
<p>'@include filename' is used to include another file. Include works relative to the directory where the parent file is in.</p>
<p>'@define a some value' will replace all occurrences of 'a' in the following text with 'some value'.</p>
<p>Fields in tables that contain white space can be enclosed in either &quot;'&quot; or &quot;&quot;&quot;. Whitespace can also be escaped with &quot;\&quot;. Quotes inside quotes are allowed but must be escaped with a backslash as well.</p>
<p><i>Sections</i></p>
<p>Config::Grammar supports hierarchical configurations through sections, whose syntax is as follows:</p>
<dl> 
<dt>Level 1</dt> 
<dd>*** section name ***</dd> 
<dt>Level 2</dt> 
<dd>+ section name</dd> 
<dt>Level 3</dt> 
<dd>++ section name</dd> 
<dt>Level n, n&gt;1</dt> 
<dd>+..+ section name (number of '+' determines level)</dd>
</dl>
<p><i>Assignments</i></p>
<p>Assignments take the form: 'variable = value', where value can be any string (can contain whitespaces and special characters). The spaces before and after the equal sign are optional.</p>
<p><i>Tabular Data</i></p>
<p>The data is interpreted as one or more columns separated by spaces.</p> <h3>Example</h3>
<p><i>Code</i></p>

<pre> use Data::Dumper;
 use Config::Grammar;
 my $RE_IP       = '\d+\.\d+\.\d+\.\d+';
 my $RE_MAC      = '[0-9a-f]{2}(?::[0-9a-f]{2}){5}';
 my $RE_HOST     = '\S+';
 my $parser = Config::Grammar-&gt;new({
   _sections =&gt; [ 'network', 'hosts' ],
   network =&gt; {
      _vars     =&gt; [ 'dns' ],
      _sections =&gt; [ &quot;/$RE_IP/&quot; ],
      dns       =&gt; {
         _doc =&gt; &quot;address of the dns server&quot;,
         _example =&gt; &quot;ns1.oetiker.xs&quot;,
         _re =&gt; $RE_HOST,
         _re_error =&gt;
            'dns must be an host name or ip address',
         },
      &quot;/$RE_IP/&quot; =&gt; {
         _doc    =&gt; &quot;Ip Adress&quot;,
         _example =&gt; '10.2.3.2',
         _vars   =&gt; [ 'netmask', 'gateway' ],
         netmask =&gt; {
            _doc =&gt; &quot;Netmask&quot;,
            _example =&gt; &quot;255.255.255.0&quot;,
            _re =&gt; $RE_IP,
            _re_error =&gt;
               'netmask must be a dotted ip address'
            },
         gateway =&gt; {
            _doc =&gt; &quot;Default Gateway address in IP notation&quot;,
            _example =&gt; &quot;10.22.12.1&quot;,
            _re =&gt; $RE_IP,
            _re_error =&gt;
               'gateway must be a dotted ip address' },
         },
      },
   hosts =&gt; {
      _doc =&gt; &quot;Details about the hosts&quot;,
      _table  =&gt; {
          _doc =&gt; &quot;Description of all the Hosts&quot;,
         _key =&gt; 0,
         _columns =&gt; 3,
         0 =&gt; {
            _doc =&gt; &quot;Ethernet Address&quot;,
            _example =&gt; &quot;0:3:3:d:a:3:dd:a:cd&quot;,
            _re =&gt; $RE_MAC,
            _re_error =&gt;
               'first column must be an ethernet mac address',
            },
         1 =&gt; {
            _doc =&gt; &quot;IP Address&quot;,
            _example =&gt; &quot;10.11.23.1&quot;,
            _re =&gt; $RE_IP,
            _re_error =&gt;
               'second column must be a dotted ip address',
            },
         2 =&gt; {
            _doc =&gt; &quot;Host Name&quot;,
            _example =&gt; &quot;tardis&quot;,
             },
         },
      },
   });
 my $args = { encoding =&gt; 'utf8' }; # the second parameter to parse() is optional
 my $cfg = $parser-&gt;parse('test.cfg', $args) or
   die &quot;ERROR: $parser-&gt;{err}\n&quot;;
 print Dumper($cfg);
 print $parser-&gt;makepod;
</pre>
<p><i>Configuration</i></p>

<pre> *** network ***
  
   dns      = 192.168.7.87
  
 + 192.168.7.64
 
   netmask  = 255.255.255.192
   gateway  = 192.168.7.65
  
 *** hosts ***
 
   00:50:fe:bc:65:11     192.168.7.97    plain.hades
   00:50:fe:bc:65:12     192.168.7.98    isg.ee.hades
   00:50:fe:bc:65:14     192.168.7.99    isg.ee.hades
</pre>
<p><i>Result</i></p>

<pre> {
   'hosts' =&gt; {
                '00:50:fe:bc:65:11' =&gt; [
                                         '00:50:fe:bc:65:11',
                                         '192.168.7.97',
                                         'plain.hades'
                                       ],
                '00:50:fe:bc:65:12' =&gt; [
                                         '00:50:fe:bc:65:12',
                                         '192.168.7.98',
                                         'isg.ee.hades'
                                       ],
                '00:50:fe:bc:65:14' =&gt; [
                                         '00:50:fe:bc:65:14',
                                         '192.168.7.99',
                                         'isg.ee.hades'
                                       ]
              },
   'network' =&gt; {
                  '192.168.7.64' =&gt; {
                                      'netmask' =&gt; '255.255.255.192',
                                      'gateway' =&gt; '192.168.7.65'
                                    },
                  'dns' =&gt; '192.168.7.87'
                }
 };
</pre> <h2>SEE ALSO</h2>
<p>Config::Grammar::Dynamic</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2005 by ETH Zurich. All rights reserved. Copyright (c) 2007 by David Schweikert. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>David Schweikert, Tobias Oetiker, Niko Tyni</p>
