---

title: "docker-network-ls(1)"
name: "docker-network-ls"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-ls/"
description: "docker-network-ls – List networks"
---

<p>docker-network-ls – List networks</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker network ls [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Lists all the networks the Engine <b>daemon</b> knows about. This includes the networks that span across multiple hosts in a cluster, for example:</p>

<pre>$ docker network ls
NETWORK ID          NAME                DRIVER          SCOPE
7fca4eb8c647        bridge              bridge          local
9f904ee27bf5        none                null            local
cf03ee007fb4        host                host            local
78b03ee04fc4        multi-host          overlay         swarm
</pre>

<p>Use the <b>--no-trunc</b> option to display the full network id:</p>

<pre>$ docker network ls --no-trunc
NETWORK ID                                                         NAME                DRIVER
18a2866682b85619a026c81b98a5e375bd33e1b0936a26cc497c283d27bae9b3   none                null                
c288470c46f6c8949c5f7e5099b5b7947b07eabe8d9a27d79a9cbf111adcbf47   host                host                
7b369448dccbf865d397c8d2be0cda7cf7edc6b0945f77d2529912ae917a0185   bridge              bridge              
95e74588f40db048e86320c6526440c504650a1ff3e9f7d60a497c4d2163e5bd   foo                 bridge    
63d1ff1f77b07ca51070a8c227e962238358bd310bde1529cf62e6c307ade161   dev                 bridge
</pre>
 <h2>Filtering</h2>
<p>The filtering flag (<b>-f</b> or <b>--filter</b>) format is a <b>key=value</b> pair. If there is more than one filter, then pass multiple flags (e.g. <b>--filter &quot;foo=bar&quot; --filter &quot;bif=baz&quot;</b>). Multiple filter flags are combined as an <b>OR</b> filter. For example, <b>-f type=custom -f type=builtin</b> returns both <b>custom</b> and <b>builtin</b> networks.</p>

<p>The currently supported filters are:</p>
<ul> <li>driver</li> <li>id (network's id)</li> <li>label (<b>label=&lt;key&gt;</b> or <b>label=&lt;key&gt;=&lt;value&gt;</b>)</li> <li>name (network's name)</li> <li>scope (<b>swarm|global|local</b>)</li> <li>type (custom|builtin)  </li>
</ul> <h3>Driver</h3>
<p>The <b>driver</b> filter matches networks based on their driver.</p>

<p>The following example matches networks with the <b>bridge</b> driver:</p>

<pre>$ docker network ls --filter driver=bridge
NETWORK ID          NAME                DRIVER
db9db329f835        test1               bridge
f6e212da9dfd        test2               bridge
</pre>
 <h3>ID</h3>
<p>The <b>id</b> filter matches on all or part of a network's ID.</p>

<p>The following filter matches all networks with an ID containing the <b>63d1ff1f77b0...</b> string.</p>

<pre>$ docker network ls --filter id=63d1ff1f77b07ca51070a8c227e962238358bd310bde1529cf62e6c307ade161
NETWORK ID          NAME                DRIVER
63d1ff1f77b0        dev                 bridge
</pre>

<p>You can also filter for a substring in an ID as this shows:</p>

<pre>$ docker network ls --filter id=95e74588f40d
NETWORK ID          NAME                DRIVER
95e74588f40d        foo                 bridge
$ docker network ls --filter id=95e
NETWORK ID          NAME                DRIVER
95e74588f40d        foo                 bridge
</pre>
 <h3>Label</h3>
<p>The <b>label</b> filter matches networks based on the presence of a <b>label</b> alone or a <b>label</b> and a value.</p>

<p>The following filter matches networks with the <b>usage</b> label regardless of its value.</p>

<pre>$ docker network ls -f &quot;label=usage&quot;
NETWORK ID          NAME                DRIVER
db9db329f835        test1               bridge              
f6e212da9dfd        test2               bridge
</pre>

<p>The following filter matches networks with the <b>usage</b> label with the <b>prod</b> value.</p>

<pre>$ docker network ls -f &quot;label=usage=prod&quot;
NETWORK ID          NAME                DRIVER
f6e212da9dfd        test2               bridge
</pre>
 <h3>Name</h3>
<p>The <b>name</b> filter matches on all or part of a network's name.</p>

<p>The following filter matches all networks with a name containing the <b>foobar</b> string.</p>

<pre>$ docker network ls --filter name=foobar
NETWORK ID          NAME                DRIVER
06e7eef0a170        foobar              bridge
</pre>

<p>You can also filter for a substring in a name as this shows:</p>

<pre>$ docker network ls --filter name=foo
NETWORK ID          NAME                DRIVER
95e74588f40d        foo                 bridge
06e7eef0a170        foobar              bridge
</pre>
 <h3>Scope</h3>
<p>The <b>scope</b> filter matches networks based on their scope.</p>

<p>The following example matches networks with the <b>swarm</b> scope:</p>

<pre>$ docker network ls --filter scope=swarm
NETWORK ID          NAME                DRIVER              SCOPE
xbtm0v4f1lfh        ingress             overlay             swarm
ic6r88twuu92        swarmnet            overlay             swarm
</pre>

<p>The following example matches networks with the <b>local</b> scope:</p>

<pre>$ docker network ls --filter scope=local
NETWORK ID          NAME                DRIVER              SCOPE
e85227439ac7        bridge              bridge              local
0ca0e19443ed        host                host                local
ca13cc149a36        localnet            bridge              local
f9e115d2de35        none                null                local
</pre>
 <h3>Type</h3>
<p>The <b>type</b> filter supports two values; <b>builtin</b> displays predefined networks (<b>bridge</b>, <b>none</b>, <b>host</b>), whereas <b>custom</b> displays user defined networks.</p>

<p>The following filter matches all user defined networks:</p>

<pre>$ docker network ls --filter type=custom
NETWORK ID          NAME                DRIVER
95e74588f40d        foo                 bridge
63d1ff1f77b0        dev                 bridge
</pre>

<p>By having this flag it allows for batch cleanup. For example, use this filter to delete all user defined networks:</p>

<pre>$ docker network rm `docker network ls --filter type=custom -q`
</pre>

<p>A warning will be issued when trying to remove a network that has containers attached.</p>
 <h2>Format</h2>
<p>Format uses a Go template to print the output. The following variables are supported:</p>
<ul> <li>.ID - Network ID</li> <li>.Name - Network name</li> <li>.Driver - Network driver</li> <li>.Scope - Network scope (local, global)</li> <li>.IPv6 - Whether IPv6 is enabled on the network or not</li> <li>.Internal - Whether the network is internal or not</li> <li>.Labels - All labels assigned to the network</li> <li>.Label - Value of a specific label for this network. For example <b>{{.Label &quot;project.version&quot;}}</b>   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--filter</b>= 	Provide filter values (e.g. &quot;driver=bridge&quot;)</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-trunc</b>[=false] 	Do not truncate the output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display network IDs</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</b></p>
