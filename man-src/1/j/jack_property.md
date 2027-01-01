---
title: "jack_property(1)"
name: "jack_property"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_property/"
description: "jack_property – JACK client to list, set and delete metadata information"
---

<p>jack_property – JACK client to list, set and delete metadata information</p> <h2>SYNOPSIS</h2>
<pre><code>jack_property -l
jack_property [ -c | -p ] -l identifier
jack_property [ -c | -p ] -l identifier key
jack_property [ -c | -p ] -s identifier key value [ type ]
jack_property [ -c | -p ] -d identifier
jack_property [ -c | -p ] -d identifier key
jack_property -D</code></pre><h2>DESCRIPTION</h2>
<p><b>jack_property</b> can be used to list, set and delete any and all metadata associated with the ports and clients of a JACK server.</p>
<p>There are three main ways to use the command. The <b>-l</b> option is used to list existing metadata. The <b>-s</b> option is used to set metadata. The <b>-d/-D</b> options are used to delete metadata.</p>
<p>The <i>identifier</i> is normally a UUID (UUIDs for ports and clients can be shown with <a href="/docs/linux/man/1-jack_lsp/">jack_lsp</a>(1)). If the <b>-c</b> option is used, then <i>identifier</i> will be interpreted as a client name, and its UUID will be looked up internally and used for the relevant metadata operation. If the <b>-p</b> option is used, then <i>identifier</i> will be interpreted as a port name and its UUID will be looked up internally and used for the relevant metadata operation.</p>
<p>The <i>key</i> is an arbitrary string that identifies the metadata to be operated upon.</p>
<p>The <i>value</i> is an arbitrary string that defines the value of the metadata to be created.</p>
<p>The <i>type</i> is an optional MIME type, given as a string. An empty type for a piece of metadata results in it being interpreted as &quot;text/UTF-8&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l</dt> 
<dd>list all metadata currently defined</dd> 
<dt>-l identifier</dt> 
<dd>list all metadata currently defined for <i>identifier</i></dd> 
<dt>-l identifier key</dt> 
<dd>show the value of the metadata associated with key for <i>identifier</i></dd> 
<dt>-d identifier</dt> 
<dd>deletes all metadata for <i>identifier</i></dd> 
<dt>-d identifier key</dt> 
<dd>deletes the metadata associated with <i>key</i> for <i>identifier</i></dd> 
<dt>-D</dt> 
<dd>delete all currently defined metadata</dd> 
<dt>-s identifier key value [ type ]</dt> 
<dd>sets the metadata associated with <i>key</i> to <i>value</i> for <i>identifer</i>, with its type set to <i>type</i> if given</dd> 
<dt>-c</dt> 
<dd>interpret a given identifier as a client name rather than a UUID</dd> 
<dt>-p</dt> 
<dd>interpret a given identifier as a port name rather than a UUID    </dd>
</dl>
