---
title: "Config::Model::Loader(3)"
name: "config-model-loader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-loader/"
description: "Config::Model::Loader – Load serialized data into config tree"
---

<p>Config::Model::Loader – Load serialized data into config tree</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 # define configuration tree object
 my $model = Config::Model-&gt;new;
  $model-&gt;create_config_class(
    name    =&gt; "Foo",
    element =&gt; [
        foo =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        bar =&gt; '*foo',
    ]
 );
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        foo =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string'
        },
        bar =&gt; '*foo',
        hash_of_nodes =&gt; {
            type       =&gt; 'hash',     # hash id
            index_type =&gt; 'string',
            cargo      =&gt; {
                type              =&gt; 'node',
                config_class_name =&gt; 'Foo'
            },
        },
        lista =&gt; {
            type =&gt; 'list',
            cargo =&gt;  {
                type =&gt; 'leaf',
                value_type =&gt; 'string'
            }
        },
        listb =&gt; '*lista',
    ],
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 # put data
 my $steps = 'foo=FOO hash_of_nodes:fr foo=bonjour -
   hash_of_nodes:en foo=hello
   ! lista=foo,bar lista:2=baz
     listb:0=foo listb:1=baz';
 $root-&gt;load( steps =&gt; $steps );
 my $s = $root-&gt;fetch_element_value('foo');      # =&gt; is 'FOO'
 $s = $root-&gt;grab_value('hash_of_nodes:en foo'); # =&gt; is 'hello'
 $s = $root-&gt;grab_value('lista:1');              # =&gt; is 'bar'
 $s = $root-&gt;grab_value('lista:2');              # =&gt; is 'baz'
 # delete some data
 $root-&gt;load( steps =&gt; 'lista~2' );
 $s = $root-&gt;grab_value('lista:2');              # =&gt; is undef
 # append some data
 $root-&gt;load( steps =&gt; q!hash_of_nodes:en foo.=" world"! );
 $s = $root-&gt;grab_value('hash_of_nodes:en foo'); # =&gt; is 'hello world'</code></pre><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model::Node to load serialized configuration data into the configuration tree.</p>
<p>Serialized data can be written by the user or produced by Config::Model::Dumper while dumping data from a configuration tree.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>The constructor should be used only by Config::Model::Node.</p>
<p>Parameters:</p>
<dl> 
<dt>start_node</dt> 
<dd>node ref of the root of the tree (of sub-root) to start the load from. Stored as a weak reference.</dd>
</dl> <h2>load string syntax</h2>
<p>The string is made of the following items (also called &quot;actions&quot;) separated by spaces. These actions can be divided in 4 groups:</p>
<ul> <li>navigation: moving up and down the configuration tree.</li> <li>list and hash operation: select, add or delete hash or list item (also known as &quot;id&quot; items)</li> <li>leaf operation: select, modify or delecte leaf value</li> <li>annotation: modify or delete configuration annotation (aka comment)</li>
</ul> <h3>navigation</h3>
<dl> 
<dt>-</dt> 
<dd>Go up one node</dd>
</dl>
<dl> 
<dt>!</dt> 
<dd>Go to the root node of the configuration tree.</dd> 
<dt>xxx</dt> 
<dd>Go down using &quot;xxx&quot; element. (For &quot;node&quot; type element)</dd> 
<dt>/xxx</dt> 
<dd>Go up until the element &quot;xxx&quot; is found. This search can be combined with one of the command specified below, e.g &quot;/a_string=&quot;foo bar&quot;&quot;</dd>
</dl> <h3>list and hash operation</h3>
<dl> 
<dt>xxx:yy</dt> 
<dd>Go down using &quot;xxx&quot; element and id &quot;yy&quot; (For &quot;hash&quot; or &quot;list&quot; element with &quot;node&quot; cargo_type). Literal &quot;\n&quot; are replaced by real &quot;\n&quot; (LF in Unix).</dd> 
<dt>xxx:.foreach_match(yy) or xxx:~yy</dt> 
<dd>Go down using &quot;xxx&quot; element and loop over the ids that match the regex specified by &quot;yy&quot;. (For &quot;hash&quot; only. This does <b>not</b> apply to &quot;list&quot; elements). <p>For instance, with &quot;OpenSsh&quot; model, you could do</p>  <pre> Host:~&quot;/.*.debian.org/&quot; user='foo-guest'
    </pre> <p>to set &quot;foo-user&quot; users for all your debian accounts.</p> <p>The leading and trailing '/' may be omitted. Be sure to surround the regexp with double quote if space are embedded in the regex.</p> <p>Note that the loop ends when the load command goes above the element where the loop is executed. For instance, the instruction below tries to execute &quot;DX=BV&quot; and &quot;int_v=9&quot; for all elements of &quot;std_id&quot; hash:</p>  <pre> std_id:~/^\w+$/ DX=Bv int_v=9
    </pre> <p>In the examples below only &quot;DX=BV&quot; is executed by the loop:</p>  <pre> std_id:~/^\w+$/ DX=Bv - int_v=9
 std_id:~/^\w+$/ DX=Bv ! int_v=9
    </pre> <p>The loop is done on all elements of the hash when no value is passed after &quot;&quot;:~&quot;&quot; (mnemonic: an empty regexp matches any value).</p> </dd> 
<dt>xxx:.rm(yy) or xxx:-yy</dt> 
<dd>Delete item referenced by &quot;xxx&quot; element and id &quot;yy&quot;. For a list, this is equivalent to &quot;splice xxx,yy,1&quot;. This command does not go down in the tree (since it has just deleted the element). I.e. a '&quot;-&quot;' is generally not needed afterwards.</dd> 
<dt>xxx:.rm_value(yy) or xxx:-=yy</dt> 
<dd>Remove the element whose value is &quot;yy&quot;. For list or hash of leaves. Does not not complain if the value to delete is not found.</dd> 
<dt>xxx:..rm_match(yy) or xxx:-~/yy/</dt> 
<dd>Remove the element whose value matches &quot;yy&quot;. For list or hash of leaves. Does not not complain if no value were deleted.</dd> 
<dt>xxx:.substitute(/yy/zz/) or xxx:=~s/yy/zz/</dt> 
<dd>Substitute a value with another. Perl switches can be used(e.g. &quot;xxx:=~s/yy/zz/gi&quot;)</dd> 
<dt>xxx:&lt;yy or xxx:.push(yy)</dt> 
<dd>Push &quot;yy&quot; value on &quot;xxx&quot; list</dd> 
<dt>xxx:&gt;yy or xxx:.unshift(yy)</dt> 
<dd>Unshift &quot;yy&quot; value on &quot;xxx&quot; list</dd> 
<dt>xxx:@ or xxx:.sort</dt> 
<dd>Sort the list</dd> 
<dt>xxx:.insert_at(yy,zz)</dt> 
<dd>Insert &quot;zz&quot; value on &quot;xxx&quot; list before <b>index</b> &quot;yy&quot;.</dd> 
<dt>xxx:.insert_before(yy,zz)</dt> 
<dd>Insert &quot;zz&quot; value on &quot;xxx&quot; list before <b>value</b> &quot;yy&quot;.</dd> 
<dt>xxx:.insert_before(/yy/,zz)</dt> 
<dd>Insert &quot;zz&quot; value on &quot;xxx&quot; list before <b>value</b> matching &quot;yy&quot;.</dd> 
<dt>xxx:.insort(zz)</dt> 
<dd>Insert &quot;zz&quot; value on &quot;xxx&quot; list so that existing alphanumeric order is preserved.</dd> 
<dt>xxx:.insort(zz)</dt> 
<dd>For hash element containing nodes: creates a new hash element with &quot;zz&quot; key on &quot;xxx&quot; hash so that existing alphanumeric order of keys is preserved. Note that all keys are sorted once this instruction is called. Following instructions are applied on the created element. I.e. putting key order aside, &quot;xxx:.insort(zz)&quot; has the same effect as &quot;xxx:zz&quot; instruction.</dd> 
<dt>xxx:.insort(zz,vv)</dt> 
<dd>For hash element containing leaves: creates a new hash element with &quot;zz&quot; key and assing value &quot;vv&quot; so that existing alphanumeric order of keys is preserved. Note that all keys are sorted once this instruction is called. Putting key order aside, &quot;xxx:.insort(zz,vv)&quot; has the same effect as &quot;xxx:zz=vv&quot; instruction.</dd> 
<dt>xxx:.ensure(zz,...)</dt> 
<dd>Ensure that list &quot;xxx&quot; contains value &quot;zz&quot;. If value &quot;zz&quot; is already stored in &quot;xxx&quot; list, this function does nothing. In the other case, value &quot;zz&quot; is inserted in alphabetical order. This function accepts a list of values separated by a comma.</dd> 
<dt>xxx:=z1,z2,z3</dt> 
<dd>Set list element &quot;xxx&quot; to list &quot;z1,z2,z3&quot;. Use &quot;,,&quot; for undef values, and &quot;&quot; for empty values. <p>I.e, for a list &quot;('a',undef,'','c')&quot;, use &quot;a,,&quot;&quot;,c&quot;.</p> </dd> 
<dt>xxx:yy=zz</dt> 
<dd>For &quot;hash&quot; element containing &quot;leaf&quot; cargo_type. Set the leaf identified by key &quot;yy&quot; to value &quot;zz&quot;. <p>Using &quot;xxx:~/yy/=zz&quot; is also possible.</p> </dd> 
<dt>xxx:.copy(yy,zz)</dt> 
<dd>copy item &quot;yy&quot; in &quot;zz&quot; (hash or list).</dd> 
<dt>xxx:.rename(yy,zz)</dt> 
<dd>rename item &quot;yy&quot; in &quot;zz&quot; (hash).</dd> 
<dt>xxx:.move(yy,zz)</dt> 
<dd>Alias to rename.</dd> 
<dt>xxx:.json(&quot;path/to/file.json/foo/bar&quot;)</dt> 
<dd>Store &quot;bar&quot; content in array or hash. This should be used to store hash or list of values. <p>You may store deep data structure. In this case, make sure that the structure of the loaded data matches the structure of the model. This won't happen by chance.</p> <p>Note that JSON module must be installed to use this function.</p> </dd> 
<dt>xxx:.clear</dt> 
<dd>Clear the hash or list.</dd>
</dl> <h3>leaf operation</h3>
<dl> 
<dt>xxx=zz</dt> 
<dd>Set element &quot;xxx&quot; to value &quot;yy&quot;. load also accepts to set elements with a quoted string. (For &quot;leaf&quot; element) Literal &quot;\n&quot; are replaced by real &quot;\n&quot; (LF in Unix). Literal &quot;\\&quot; are replaced by &quot;\&quot;. <p>For instance &quot;foo=&quot;a quoted string&quot;&quot; or &quot;foo=&quot;\&quot;bar\&quot; and \&quot;baz\&quot;&quot;&quot;.</p> </dd> 
<dt>xxx=~s/foo/bar/</dt> 
<dd>Apply the substitution to the value of xxx. &quot;s/foo/bar/&quot; is the standard Perl &quot;s&quot; substitution pattern. <p>Patterns with white spaces must be surrounded by quotes:</p>  <pre>  xxx=~&quot;s/foo bar/bar baz/&quot;
    </pre> <p>Perl pattern modifiers are accepted</p>  <pre>  xxx=~s/FOO/bar/i
    </pre> </dd> 
<dt>xxx~</dt> 
<dd>Undef element &quot;xxx&quot;</dd> 
<dt>xxx.=zzz</dt> 
<dd>Appends &quot;zzz&quot; value to current value (valid for &quot;leaf&quot; elements).</dd> 
<dt>xxx=.<b>set_to_standard_value()</b></dt> 
<dd>Set to standard value. Standard value is like a suggested value which requires an action from user to be set. &quot;set_to_std_value&quot; is also accepted.</dd> 
<dt>xxx=.file(yyy)</dt> 
<dd>Store the content of file &quot;yyy&quot; in element &quot;xxx&quot;. <p>Store STDIN in value xxx when &quot;yyy&quot; is '-'.</p> </dd> 
<dt>xxx=.json(path/to/data.json/foo/bar)</dt> 
<dd>Open file &quot;data.json&quot; and store value from JSON data extracted with &quot;foo/bar&quot; subpath. <p>For instance, if &quot;data.json&quot; contains:</p>  <pre> {
    &quot;foo&quot;: {
       &quot;bar&quot;: 42
    }
 }
    </pre> <p>The instruction &quot;baz=.json(data.json/foo/bar)&quot; stores 42 in &quot;baz&quot; element.</p> </dd> 
<dt>xxx=.yaml(path/to/data.yaml/0/foo/bar)</dt> 
<dd>Open file &quot;data.yaml&quot; and store value from YAML data extracted with &quot;0/foo/bar&quot; subpath. <p>Since a YAML file can contain several documents (separated by &quot;---&quot; lines, the subpath must begin with a number to select the document containing the required value.</p> <p>For instance, if &quot;data.yaml&quot; contains:</p>  <pre>  ---
  foo:
    bar: 42
    </pre> <p>The instruction &quot;baz=.yaml(data.yaml/0/foo/bar)&quot; stores 42 in &quot;baz&quot; element.</p> <p>Note that YAML::PP module must be installed to use this function.</p> </dd> 
<dt>xxx=.ini(path/to/data.ini/foo/bar)</dt> 
<dd>Open file &quot;data.ini&quot; and store value from INI data extracted with &quot;foo/bar&quot; subpath. INI files contains sections and parameter, so the subpath must contains at most 2 elements. <p>For instance, if &quot;data.ini&quot; contains:</p>  <pre>  [foo]
    bar = 42
    </pre> <p>The instruction &quot;baz=.ini(data.ini/foo/bar)&quot; stores 42 in &quot;baz&quot; element.</p> <p>Note that Config::INI::Reader module must be installed to use this function.</p> </dd> 
<dt>xxx=.env(yyy)</dt> 
<dd>Store the content of environment variable &quot;yyy&quot; in element &quot;xxx&quot;.</dd>
</dl> <h3>annotation</h3>
<dl> 
<dt>xxx#zzz or xxx:yyy#zzz</dt> 
<dd>Element annotation. Can be quoted or not quoted. Note that annotations are always placed at the end of an action item. <p>I.e. &quot;foo#comment&quot;, &quot;foo:bar#comment&quot; or &quot;foo:bar=baz#comment&quot; are valid. &quot;foo#comment:bar&quot; is <b>not</b> valid.</p> </dd>
</dl> <h3>Quotes</h3>
<p>You can surround indexes and values with single or double quotes. E.g.:</p>

<pre>  a_string='&quot;foo&quot; and &quot;bar&quot;'
</pre>
<p>Single quotes were added in version 2.153.</p> <h2>Examples</h2>
<p>You can use cme to modify configuration with &quot;cme modify&quot; command.</p>
<p>For instance, if Config::Model::Ssh is installed, you can run:</p>

<pre> cme modify ssh 'ControlMaster=auto ControlPath=&quot;~/.ssh/master-%r@%n:%p&quot;'
</pre>
<p>To delete &quot;Host *&quot; entry:</p>

<pre> cme modify ssh 'Host:-&quot;*&quot;'
</pre>
<p>To specify 2 &quot;Host&quot; with a single command:</p>

<pre> cme modify ssh 'Host:&quot;foo* bar*&quot; ForwardX11=yes HostName=&quot;foo.com&quot; - Host:baz HostName=&quot;baz.com&quot;'
</pre>
<p>Note the '&quot;-&quot;' used to go up one node before &quot;&quot;Host:baz&quot;&quot;. In this case, &quot;up one node&quot; leads to the &quot;root node&quot;, so &quot;&quot;!&quot;&quot; could also be used instead of &quot;&quot;-&quot;&quot;:</p>

<pre> cme modify ssh 'Host:&quot;foo* bar*&quot; ForwardX11=yes HostName=&quot;foo.com&quot; ! Host:baz HostName=&quot;baz.com&quot;'
</pre>
<p>Let's modify now the host name of using a &quot;.org&quot; domain instead of &quot;.com&quot;. The &quot;:~&quot; operator uses a regexp to loop over several Host entries:</p>

<pre> cme modify ssh 'Host:~/ba[rz]/ HostName=~s/.com$/.org/'
</pre>
<p>Now that ssh config is mucked up with dummy entries, let's clean up:</p>

<pre> cme modify ssh 'Host:-&quot;baz&quot; Host:-&quot;foo* bar*&quot;'
</pre> <h2>Methods</h2> <h3>load</h3>
<p>Load data into the node tree (from the node passed with &quot;node&quot;) and fill values as we go following the instructions passed with &quot;steps&quot;. (&quot;steps&quot; can also be an array ref).</p>
<p>Parameters are:</p>
<dl> 
<dt>steps (or step)</dt> 
<dd>A string or an array ref containing the steps to load. See &quot;load string syntax&quot; in above for a description of the string.</dd> 
<dt>check</dt> 
<dd>Whether to check values while loading. Either &quot;yes&quot; (default), &quot;no&quot; or &quot;skip&quot;. Bad values are discarded when &quot;check&quot; is set to &quot;skip&quot;.</dd> 
<dt>caller_is_root</dt> 
<dd>Change the target of the &quot;!&quot; command: when set, the &quot;!&quot; command go to caller node instead of going to root node. (default is false)</dd>
</dl> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model,Config::Model::Node,Config::Model::Dumper</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
