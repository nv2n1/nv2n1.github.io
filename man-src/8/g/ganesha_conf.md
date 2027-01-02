---
title: "ganesha_conf(8)"
name: "ganesha_conf"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha_conf/"
description: "ganesha_conf – Ganesha configuration editor"
---

<p>ganesha_conf – Ganesha configuration editor</p>
 <h2>SYNOPSIS</h2>
<pre><code>ganesha_conf set &lt;block-description&gt; [--key1 value1 [--key2 value2]...]
ganesha_conf del &lt;block-description&gt; [--key1 [--key2 ]...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>set</b> command adds or changes the given key value parameters in the block. It also creates the block if the block corresponding to the given <i>block description</i> (see section <b>BLOCK DESCRIPTION</b> below) is not present in the configuration.</p>
<p>The <b>del</b> command deletes given keys from the ganesha configuration block described by the block description. It will delete the block itself if no keys are provided.</p>
 <h2>BLOCK DESCRIPTION:</h2>
<p><i>Block description</i> is a list of block names and possibly some key value parameters that uniquely identify a ganesha configuration block.</p>
<p>NFS Ganesha configuration file contains a list of blocks. Each block starts with a block <b>name</b> followed by a <b>left brace,</b> then a list of <b>key = value;</b> entries. The block may optionally have <b>sub blocks</b> (note the recursive definition!). Finally, the block ends with a <b>right brace.</b> (Note that <b>key = value;</b> entries can come after a sub block as well, but we don't allow this with ganesha_conf editor! All key value entries should come before any sub blocks.)</p>
<p>An example of a ganesha configuration block:</p>

<pre>nfs_core_param {
    Nb_Worker = 256;
    Clustered = TRUE;
    NFS_Protocols = 3,4;
}</pre><p>Since there should be only one <b>nfs_core_param</b> block, we just need the name of the block to uniquely identify it. So &quot;nfs_core_param&quot; would be its block description!</p>
<p>An example of a ganesha configuration block with a couple sub blocks:</p>

<pre>log {
    default_log_level = EVENT;
    format {
        date_format = ISO-8601;
        time_format = ISO-8601;
        thread_name = TRUE;
    }
    components {
        all = EVENT;
    }
}</pre><p>Ganesha configuration should have only one <b>log</b> block as well, so &quot;log&quot; would identify the log block. To identify <b>format</b> sub block inside the <b>log</b> block, &quot;log format&quot; would be the block description for the above <b>format</b> sub block. Similarly &quot;log components&quot; would be the block description for the above <b>components</b> sub block.</p>
<p>An <b>export</b> block is special in that there can be many export blocks, one for each export. A <b>client</b> block is also special. There can be many <b>client</b> blocks and they are always sub blocks inside <b>export</b> blocks. <i>export_id</i> key value uniquely identifies an <b>export</b> block. <i>clients</i> key value uniquely identifies a <b>client</b> block inside a given <b>export</b> block.</p>
<p>Here are couple <b>export</b> blocks with couple <b>client</b> blocks in them:</p>

<pre>export {
    export_id = 1;
    path = /fs1/export1;
    pseudo = /fs1/export1;
    manage_gids = true;
    client {
        clients = 192.168.122.31;
        access_type = RW;
    }
    client {
        clients = *;
        access_type = RO;
    }
}
export {
    export_id = 2;
    path = /fs1/export2;
    pseudo = /fs1/export2;
    manage_gids = true;
    client {
        clients = 192.168.122.31;
        access_type = RW;
    }
    client {
        clients = 192.168.122.32;
        access_type = RO;
    }
}</pre><p>To identify the correct <b>export</b> block, we need to supply its <i>export_id.</i> For example &quot;export export_id 2&quot; identifies the second <b>export</b> block above. <b>export</b> blocks can be uniquely identified by <i>pseudo</i> or <i>path</i> keys in some environments. One could specify &quot;export path /fs1/export2&quot; to identify the second <b>export</b> block as well. Similarly, a <b>client</b> block needs additional <i>clients</i> key value to identify the correct <b>client</b> block. For example, &quot;export export_id 2 client clients 192.168.122.31&quot; identifies the first <b>client</b> block in the second <b>export</b> block above!</p>
 <h2>EXAMPLES:</h2>
<p>1. To change number of ganesha worker threads:</p>
<p>ganesha_conf set nfs_core_param --nb_worker 256</p>
<p>2. To change the date and time format of ganesha log messages:</p>
<p>ganesha_conf set log format --date_format ISO-8601 --time_format ISO-8601</p>
<p>3. Create an export and allow client with IP address 192.168.122.31 to be able to do read write and all other clients to do read only:</p>
<p>ganesha_conf set export path /fs1/export2 --export_id 2 --pseudo /fs1/export2 --manage_gids true <br/> ganesha_conf set export path /fs1/export2 client clients 192.168.122.31 --access_type RW <br/> ganesha_conf set export path /fs1/export2 client clients 192.168.122.32 --access_type RO</p>
 <h2>NOTES:</h2>
<p><b>ganesha_conf</b> by default uses /etc/ganesha/ganesha.conf file as the configuration file. If your environment uses a different file (or set of files), you can use <b>CONFFILE</b> environment variable to override the default configuration file. For example, &quot;CONFFILE=/etc/ganesha/ganesha.main.conf ganesha_conf set nfs_core_param --nb_worker 256&quot; will use /etc/ganesha/ganesha.main.conf file for changing the worker threads.</p>
<p><b>ganesha_conf</b> can't handle comments within a block at this point.</p>
<p>Neither block descriptions nor key value parameters are verified to be valid ganesha configuration blocks or parameter values currently.</p>
