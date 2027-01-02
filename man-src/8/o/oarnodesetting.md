---
title: "oarnodesetting(8)"
name: "oarnodesetting"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oarnodesetting/"
description: "oarnodesetting – Change the state and properties of resources in OAR."
---

<p>oarnodesetting – Change the state and properties of resources in OAR.</p> <h2>SYNOPSIS</h2>
<p>oarnodesetting -a -h hostname [-p "property=value" [-p ...]]</p><p>oarnodesetting -h hostname [-s state] [-p "property=value" [-p ...]] [-m on | off]] [-d on | off]</p><p>oarnodesetting -r resource_id [-s state] [-p "property=value" [-p ...]] [-m on | off]] [-d on | off]</p><p>oarnodesetting --sql "SQL where clause" [-s state] [-p "property=value" [-p ...]] [-m on | off]] [-d on | off]</p><h2>DESCRIPTION</h2>
<p>This command is used to Change the state and properties of resources in OAR.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r, --resource</b> [resource id]</dt> 
<dd>Resource id of the resource to modify</dd> 
<dt><b>-h, --hostname</b> [hostname]</dt> 
<dd>Hostname for the resources to modify</dd> 
<dt><b>--sql</b> [SQL]</dt> 
<dd>Select resources to modify from database using a SQL where clause on the resource table (e.g.: &quot;type = 'default'&quot;)</dd> 
<dt><b>-f, --file</b> [file]</dt> 
<dd>Get a hostname list from a file (1 hostname by line) for resources to modify</dd> 
<dt><b>-a, --add</b></dt> 
<dd>Add a new resource.</dd> 
<dt><b>-s, --state</b> STATE</dt> 
<dd>Set the new state of the resource. Possible states are: Alive, Absent, Dead and Suspected.</dd> 
<dt><b>-m, --maintenance</b> [on|off]</dt> 
<dd>Set/unset maintenance mode for resources, this is equivalent to setting its state to Absent and its available_upto to 0</dd> 
<dt><b>-d, --drain</b> [on|off]</dt> 
<dd>Prevent new job to be scheduled on resources, this is equivalent to setting the drain property to YES</dd> 
<dt><b>-p, --property</b> [&quot;property=value&quot;]</dt> 
<dd>Set the property of resources to the given value.</dd> 
<dt><b>-p, --property</b> [property!]</dt> 
<dd>Unset the property of resources.</dd> 
<dt><b>-n, --nowait</b></dt> 
<dd>Do not wait for job ends when resources switch to Absent or Dead.</dd> 
<dt><b>--last-property-value</b> [property]</dt> 
<dd>Get the last value used for a property (as sorted by SQL's ORDER BY DESC)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>oarnodesetting -s Alive -h node012</dt> 
 
<dt>oarnodesetting -s Absent -r 21</dt> 
 
<dt>oarnodesetting -p mem=512 -h node012</dt> 
 
<dt>oarnodesetting -p &quot;cpu_model=Xeon Gold 5120&quot; -h node012</dt> 
 
<dt>oarnodesetting -p gpu! --sql &quot;gpucount = 0&quot;</dt> 

</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2021 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
