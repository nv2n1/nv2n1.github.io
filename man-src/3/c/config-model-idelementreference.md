---
title: "Config::Model::IdElementReference(3)"
name: "config-model-idelementreference"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-idelementreference/"
description: "Config::Model::IdElementReference – Refer to id element(s) and extract keys"
---

<p>Config::Model::IdElementReference – Refer to id element(s) and extract keys</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> # synopsis shows an example of model of a network to use references
 use Config::Model;
 my $model = Config::Model-&gt;new;
 # model of several hosts with several NICs
 $model-&gt;create_config_class(
    name      =&gt; 'Host',
    'element' =&gt; [
        ip_nic =&gt; {
            type       =&gt; 'hash',
            index_type =&gt; 'string',
            cargo      =&gt; {
                type       =&gt; 'leaf',
                value_type =&gt; 'uniline',
            }
        },
    ]
 );
 # model to choose a master host and a master NIC (whatever that may be)
 # among configured hosts. Once these 2 are configured, the model computes
 # the master IP
 $model-&gt;create_config_class(
    name =&gt; "MyNetwork",
    element =&gt; [
        host =&gt; {
            type       =&gt; 'hash',
            index_type =&gt; 'string',
            cargo      =&gt; {
                type              =&gt; 'node',
                config_class_name =&gt; 'Host'
            },
        },
        # master_host is one of the configured hosts
        master_host =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'reference', # provided by tConfig::Model::IdElementReference
            refer_to   =&gt; '! host'
        },
        # master_nic is one NIC of the master host
        master_nic =&gt; {
            type              =&gt; 'leaf',
            value_type        =&gt; 'reference', # provided by tConfig::Model::IdElementReference
            computed_refer_to =&gt; {            # provided by Config::Model::ValueComputer
                formula   =&gt; '  ! host:$h ip_nic ',
                variables =&gt; { h =&gt; '- master_host' }
            }
        },
        # provided by Config::Model::ValueComputer
        master_ip =&gt; {
            type       =&gt; 'leaf',
            value_type =&gt; 'string',
            compute    =&gt; {
                formula   =&gt; '$ip',
                variables =&gt; {
                    h   =&gt; '- master_host',
                    nic =&gt; '- master_nic',
                    ip  =&gt; '! host:$h ip_nic:$nic'
                }
            }
        },
    ],
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyNetwork' );
 my $root = $inst-&gt;config_root ;
 # configure hosts on my network
 my $steps = 'host:foo ip_nic:eth0=192.168.0.1 ip_nic:eth1=192.168.1.1 -
             host:bar ip_nic:eth0=192.168.0.2 ip_nic:eth1=192.168.1.2 -
             host:baz ip_nic:eth0=192.168.0.3 ip_nic:eth1=192.168.1.3 ';
 $root-&gt;load( steps =&gt; $steps );
 print "master host can be one of ",
   join(' ',$root-&gt;fetch_element('master_host')-&gt;get_choice),"\n" ;
 # prints: master host can be one of bar baz foo
 # choose master host
 $root-&gt;load('master_host=bar') ;
 print "master NIC of master host can be one of ",
 join(' ',$root-&gt;fetch_element('master_nic')-&gt;get_choice),"\n" ;
 # prints: master NIC of master host can be one of eth0 eth1
 # choose master nic
 $root-&gt;load('master_nic=eth1') ;
 # check what is the master IP computed by the model
 print "master IP is ",$root-&gt;grab_value('master_ip'),"\n";
 # prints master IP is 192.168.1.2</code></pre><h2>DESCRIPTION</h2>
<p>This class is user by Config::Model::Value to set up an enumerated value where the possible choice depends on the key of a Config::Model::HashId or the content of a Config::Model::ListId object.</p>
<p>This class is also used by Config::Model::CheckList to define the checklist items from the keys of another hash (or content of a list).</p> <h2>CONSTRUCTOR</h2>
<p>Construction is handled by the calling object (Config::Model::Node).</p> <h2>Config class parameters</h2>
<dl> 
<dt>refer_to</dt> 
<dd>&quot;refer_to&quot; is used to specify a hash element that is used as a reference. &quot;refer_to&quot; points to an array or hash element in the configuration tree using the path syntax (See &quot;grab&quot; in Config::Model::Role::Grab for details).</dd> 
<dt>computed_refer_to</dt> 
<dd>When &quot;computed_refer_to&quot; is used, the path is computed using values from several elements in the configuration tree. &quot;computed_refer_to&quot; is a hash with 2 mandatory elements: &quot;formula&quot; and &quot;variables&quot;.</dd>
</dl>
<p>The available choice of this (computed or not) reference value is made from the available keys of the &quot;referred_to&quot; hash element or the values of the &quot;referred_to&quot; array element.</p>
<p>The example means the the value must correspond to an existing host:</p>

<pre> value_type =&gt; 'reference',
 refer_to =&gt; '! host'
</pre>
<p>This example means the the value must correspond to an existing lan within the host whose Id is specified by hostname:</p>

<pre> value_type =&gt; 'reference',
 computed_refer_to =&gt; {
      formula =&gt; '! host:$a lan',
      variables =&gt; { a =&gt; '- hostname' }
 }
</pre>
<p>If you need to combine possibilities from several hash, use the &quot;&quot;+&quot;&quot; token to separate 2 paths:</p>

<pre> value_type =&gt; 'reference',
 computed_refer_to =&gt; {
     formula =&gt; '! host:$a lan + ! host:foobar lan',
     variables =&gt; { a =&gt; '- hostname' }
 }
</pre>
<p>You can specify &quot;refer_to&quot; or &quot;computed_refer_to&quot; with a &quot;choice&quot; argument so the possible enum value will be the combination of the specified choice and the referred_to values.</p> <h2>Methods</h2> <h3>reference_info</h3>
<p>Returns a human readable string with explains how is retrieved the reference. This method is mostly used to construct an error messages.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Value, Config::Model::AnyId, Config::Model::CheckList</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
