---
title: "Config::Model::CheckList(3)"
name: "config-model-checklist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-checklist/"
description: "Config::Model::CheckList – Handle check list element"
---

<p>Config::Model::CheckList – Handle check list element</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
 $model-&gt;create_config_class(
    name =&gt; "MyClass",
    element =&gt; [
        # type check_list uses Config::Model::CheckList
        my_check_list =&gt; {
            type   =&gt; 'check_list',
            choice =&gt; [ 'A', 'B', 'C', 'D' ],
            help   =&gt; {
                A =&gt; 'A effect is this',
                D =&gt; 'D does that',
            }
        },
    ],
 );
 my $inst = $model-&gt;instance( root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root;
 # put data
 $root-&gt;load( steps =&gt; 'my_check_list=A' );
 my $obj = $root-&gt;grab('my_check_list');
 my $v = $root-&gt;grab_value('my_check_list');
 print "check_list value '$v' with help '", $obj-&gt;get_help($v), "'\n";
 # more data
 $obj-&gt;check('D');
 $v = $root-&gt;grab_value('my_check_list');
 print "check_list new value is '$v'\n";   # prints check_list new value is 'A,D'</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a check list element for a Config::Model::Node. In other words, this class provides a list of booleans items. Each item can be set to 1 or 0.</p>
<p>The available items in the check list can be :</p>
<ul> <li>A fixed list (with the &quot;choice&quot; parameter)</li> <li>A dynamic list where the available choice are the keys of another hash of the configuration tree. See &quot;Choice reference&quot; for details.</li>
</ul> <h2>CONSTRUCTOR</h2>
<p>CheckList object should not be created directly.</p> <h2>CheckList model declaration</h2>
<p>A check list element must be declared with the following parameters:</p>
<dl> 
<dt>type</dt> 
<dd>Always &quot;checklist&quot;.</dd> 
<dt>choice</dt> 
<dd>A list ref containing the check list items (optional)</dd> 
<dt>refer_to</dt> 
<dd>This parameter is used when the keys of a hash are used to specify the possible choices of the check list. &quot;refer_to&quot; point to a hash or list element in the configuration tree. See &quot;Choice reference&quot; for details. (optional)</dd> 
<dt>computed_refer_to</dt> 
<dd>Like &quot;refer_to&quot;, but use a computed value to find the hash or list element in the configuration tree. See &quot;Choice reference&quot; for details. (optional)</dd> 
<dt>default_list</dt> 
<dd>List ref to specify the check list items which are &quot;on&quot; by default. (optional)</dd> 
<dt>ordered</dt> 
<dd>Specify whether the order of checked items must be preserved.</dd> 
<dt>help</dt> 
<dd>Hash ref to provide information on the check list items.</dd> 
<dt>warp</dt> 
<dd>Used to provide dynamic modifications of the check list properties See Config::Model::Warper for details</dd>
</dl>
<p>For example:</p>
<ul> <li>A check list with help:  <pre> choice_list =&gt; {
     type   =&gt; 'check_list',
     choice =&gt; ['A' .. 'Z'],
     help   =&gt; { A =&gt; 'A help', E =&gt; 'E help' } ,
 },
    </pre> </li> <li>A check list with default values:  <pre> choice_list_with_default =&gt; {
     type =&gt; 'check_list',
     choice     =&gt; ['A' .. 'Z'],
     default_list   =&gt; [ 'A', 'D' ],
 },
    </pre> </li> <li>A check list whose available choice and default change depending on the value of the &quot;macro&quot; parameter:  <pre> warped_choice_list =&gt; {
     type =&gt; 'check_list',
     warp =&gt; {
         follow =&gt; { m =&gt; '- macro'},
         rules  =&gt; [
          {
             when =&gt; '$m eq &quot;AD&quot;',
             apply =&gt; {
                 choice =&gt; [ 'A' .. 'D' ],
                 default_list =&gt; ['A', 'B' ]
             },
          },
          {
             when =&gt; '$m eq &quot;AH&quot;',
             apply =&gt; { choice =&gt; [ 'A' .. 'H' ] },
          }
        ]
     }
 },
    </pre> </li>
</ul> <h2>Introspection methods</h2>
<p>The following methods returns the checklist parameter :</p>
<dl> 
<dt>refer_to</dt> 
 
<dt>computed_refer_to</dt> 

</dl> <h2>Choice reference</h2>
<p>The choice items of a check_list can be given by another configuration element. This other element can be:</p>
<ul> <li>The keys of a hash</li> <li>Another checklist. In this case only the checked items of the other checklist are available.</li>
</ul>
<p>This other hash or other checklist is indicated by the &quot;refer_to&quot; or &quot;computed_refer_to&quot; parameter. &quot;refer_to&quot; uses the syntax of the &quot;steps&quot; parameter of grab(...)</p>
<p>See refer_to parameter.</p> <h3>Reference examples</h3>
<ul> <li>A check list where the available choices are the keys of &quot;my_hash&quot; configuration parameter:  <pre> refer_to_list =&gt; {
     type =&gt; 'check_list',
     refer_to =&gt; '- my_hash'
 },
    </pre> </li> <li>A check list where the available choices are the checked items of &quot;other_check_list&quot; configuration parameter:  <pre> other_check_list =&gt; {
     type =&gt; 'check_list',
     choice =&gt; [qw/A B C/]
 },
 refer_to_list =&gt; {
     type =&gt; 'check_list',
     refer_to =&gt; '- other_check_list'
 },
    </pre> </li> <li>A check list where the available choices are the keys of &quot;my_hash&quot; and &quot;my_hash2&quot; and &quot;my_hash3&quot; configuration parameter:  <pre> refer_to_3_lists =&gt; {
     type =&gt; 'check_list',
     refer_to =&gt; '- my_hash + - my_hash2   + - my_hash3'
 },
    </pre> </li> <li>A check list where the available choices are the specified choice and the choice of &quot;refer_to_3_lists&quot; and a hash whose name is specified by the value of the &quot;indirection&quot; configuration parameter (this example is admittedly convoluted):  <pre> refer_to_check_list_and_choice =&gt; {
     type =&gt; 'check_list',
     computed_refer_to =&gt; {
         formula =&gt; '- refer_to_2_list + - $var',
         variables =&gt; {
             var =&gt; '- indirection '
         }
     },
     choice  =&gt; [qw/A1 A2 A3/],
 },
    </pre> </li>
</ul> <h2>Methods</h2> <h3>get_type</h3>
<p>Returns &quot;check_list&quot;.</p> <h3>cargo_type</h3>
<p>Returns 'leaf'.</p> <h3>check</h3>
<p>Set choice. Parameter is either a list of choices to set or a list ref and some optional parameter. I.e:</p>

<pre>  check (\@list, check =&gt; 'skip') ;
</pre>
<p>&quot;check&quot; parameter decide on behavior in case of invalid choice value: either die (if yes) or discard bad value (if skip)</p> <h3>uncheck</h3>
<p>Unset choice. Parameter is either a list of choices to unset or a list ref and some optional parameter. I.e:</p>

<pre>  uncheck (\@list, check =&gt; 'skip') ;
</pre>
<p>&quot;check&quot; parameter decide on behavior in case of invalid choice value: either die (if yes) or discard bad value (if skip)</p> <h3>is_checked</h3>
<p>Parameters: &quot;( choice, [ check =&gt; yes|skip ] , [ mode =&gt; ... ])&quot;</p>
<p>Return 1 if the given &quot;choice&quot; was set. Returns 0 otherwise.</p>
<p>&quot;check&quot; parameter decide on behavior in case of invalid choice value: either die (if yes) or discard bad value (if skip)</p>
<p>&quot;mode&quot; is either: custom standard preset default layered upstream_default</p> <h3>has_data</h3>
<p>Return true if the check_list contains a set of checks different from default or upstream default set of check.</p> <h3>get_choice</h3>
<p>Returns an array of all items names that can be checked (i.e. that can have value 0 or 1).</p> <h3>get_help</h3>
<p>Parameters: &quot;(choice_value)&quot;</p>
<p>Return the help string on this choice value</p> <h3>get_info</h3>
<p>Returns a list of information related to the check list. See &quot;get_info&quot; in Config::Model::Value for more details.</p> <h3>clear</h3>
<p>Reset the check list (can also be called as &quot;clear_values&quot;)</p> <h3>clear_item</h3>
<p>Parameters: &quot;(choice_value)&quot;</p>
<p>Reset an element of the checklist.</p> <h3>get_checked_list_as_hash</h3>
<p>Accept a parameter (referred below as &quot;mode&quot; parameter) similar to &quot;mode&quot; in &quot;fetch&quot; in Config::Model::Value.</p>
<p>Returns a hash (or a hash ref) of all items. The boolean value is the value of the hash.</p>
<p>Example:</p>

<pre> { A =&gt; 0, B =&gt; 1, C =&gt; 0 , D =&gt; 1}
</pre>
<p>By default, this method returns all items set by the user, or items set in preset mode or checked by default.</p>
<p>With a &quot;mode&quot; parameter set to a value from the list below, this method returns:</p>
<dl> 
<dt>backend</dt> 
<dd>The value written in config file, (ie. set by user or by layered data or preset or default)</dd> 
<dt>custom</dt> 
<dd>The list entered by the user. An empty list is returned if the list of checked items is identical to the list of items checked by default. The whole list of checked items is returned as soon as <b>one</b> item is different from standard value.</dd> 
<dt>preset</dt> 
<dd>The list entered in preset mode</dd> 
<dt>standard</dt> 
<dd>The list set in preset mode or checked by default.</dd> 
<dt>default</dt> 
<dd>The default list (defined by the configuration model)</dd> 
<dt>layered</dt> 
<dd>The list specified in layered mode.</dd> 
<dt>upstream_default</dt> 
<dd>The list implemented by upstream project (defined in the configuration model)</dd> 
<dt>user</dt> 
<dd>The set that is active in the application. (ie. set by user or by layered data or preset or default or upstream_default)</dd> 
<dt>non_upstream_default</dt> 
<dd>The choice set by user or by layered data or preset or default.</dd>
</dl> <h3>get_checked_list</h3>
<p>Parameters: &quot;( &lt; mode &gt; )&quot;</p>
<p>Returns a list (or a list ref) of all checked items (i.e. all items set to 1).</p> <h3>fetch</h3>
<p>Parameters: &quot;( &lt; mode &gt; )&quot;</p>
<p>Returns a string listing the checked items (i.e. &quot;A,B,C&quot;)</p> <h3>get</h3>
<p>Parameters: &quot;( path [, &lt; mode&gt; ] )&quot;</p>
<p>Get a value from a directory like path.</p> <h2>Method to check or clear items in the check list</h2>
<p>All these methods accept an optional &quot;check&quot; parameter that can be:</p>
<dl> 
<dt>yes</dt> 
<dd>A wrong item to check trigger an exception (default)</dd> 
<dt>skip</dt> 
<dd>A wrong item trigger a warning</dd> 
<dt>no</dt> 
<dd>A wrong item is ignored</dd>
</dl> <h3>set</h3>
<p>Parameters: &quot;( path, items_to_set, [ check =&gt; [ yes | no | skip ] ] )&quot;</p>
<p>Set a checklist with a directory like path. Since a checklist is a leaf, the path should be empty.</p>
<p>The values are a comma separated list of items to set in the check list.</p>
<p>Example :</p>

<pre>  $leaf-&gt;set('','A,C,Z');
  $leaf-&gt;set('','A,C,Z', check =&gt; 'skip');
</pre> <h3>set_checked_list</h3>
<p>Set all passed items to checked (1). All other available items in the check list are set to 0.</p>
<p>Example, for a check list that contains A B C and D check items:</p>

<pre>  # set cl to A=0 B=1 C=0 D=1
  $cl-&gt;set_checked_list('B','D')
  $cl-&gt;set_checked_list( [ 'B','D' ])
  $cl-&gt;set_checked_list( [ 'B','D' ], check =&gt; 'yes')
</pre> <h3>store_set</h3>
<p>Alias to &quot;set_checked_list&quot;, so a list and a check_list can use the same store method</p> <h3>store</h3>
<p>Set all items listed in a string to checked. The items must be separated by commas. All other available items in the check list are set to 0.</p>
<p>Example:</p>

<pre>  $cl-&gt;store('B, D')
  $cl-&gt;store( value =&gt; 'B,C' )
  $cl-&gt;store( value =&gt; 'B,C', check =&gt; 'yes' )
</pre> <h3>load</h3>
<p>Alias to &quot;store&quot;.</p> <h3>set_checked_list_as_hash</h3>
<p>Set check_list items. Missing items in the given hash of parameters are cleared (i.e. set to undef).</p>
<p>Example for a check list containing A B C D</p>

<pre>  $cl-&gt;set_checked_list_as_hash( { A =&gt; 1, B =&gt; 0} , check =&gt; 'yes' )
  # result A =&gt; 1 B =&gt; 0 , C and D are undef
</pre> <h3>load_data</h3>
<p>Load items as an array or hash ref. Array is forwarded to set_checked_list , and hash is forwarded to set_checked_list_as_hash.</p>
<p>Example:</p>

<pre> $cl-&gt;load_data(['A','B']) # cannot use check param here
 $cl-&gt;load_data( data =&gt; ['A','B'])
 $cl-&gt;load_data( data =&gt; ['A','B'], check =&gt; 'yes')
 $cl-&gt;load_data( { A =&gt; 1, B =&gt; 1 } )
 $cl-&gt;load_data( data =&gt; { A =&gt; 1, B =&gt; 1 }, check =&gt; 'yes')
</pre> <h3>is_bad_mode</h3>
<p>Accept a mode parameter. This function checks if the mode is accepted by &quot;fetch&quot; method. Returns an error message if not. For instance:</p>

<pre> if (my $err = $val-&gt;is_bad_mode('foo')) {
    croak &quot;my_function: $err&quot;;
 }
</pre>
<p>This method is intented as a helper ti avoid duplicating the list of accepted modes for functions that want to wrap fetch methods (like Config::Model::Dumper or Config::Model::DumpAsData)</p> <h2>Ordered checklist methods</h2>
<p>All the methods below are valid only for ordered checklists.</p> <h3>swap</h3>
<p>Parameters: &quot;( choice_a, choice_b)&quot;</p>
<p>Swap the 2 given choice in the list. Both choice must be already set.</p> <h3>move_up</h3>
<p>Parameters: &quot;( choice )&quot;</p>
<p>Move the choice up in the checklist.</p> <h3>move_down</h3>
<p>Parameters: &quot;( choice )&quot;</p>
<p>Move the choice down in the checklist.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node, Config::Model::AnyId, Config::Model::ListId, Config::Model::HashId, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
