---
title: "crm_master(8)"
name: "crm_master"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_master/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker &#8211; Part of the Pacemaker cluster resource manager</p>
<h2>Synopsis</h2>
<p><code>crm_master</code> <i>command </i>[<i>options</i>]</p>
<h2>Description</h2>
<p>crm_master &#8211; A convenience wrapper for crm_attribute </p>
<p> Set, update or delete a resource&#8217;s promotion score </p>
<p> This program should normally only be invoked from inside an OCF resource agent</p>
<h2>Options</h2>
<dl>
<dt><code>--help</code></dt>
<dd>This text</dd>
<dt><code>--version</code></dt>
<dd>Version information</dd>
<dt><code>-V</code>, <code>--verbose</code></dt>
<dd>Increase debug output</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd>Print only the value on stdout</dd></dl>
<h3>Commands:</h3>
<dl>
<dt><code>-G</code>, <code>--query</code></dt>
<dd>Query the current value of the attribute/option</dd>
<dt><code>-v</code>, <code>--update</code>=<i>value</i></dt>
<dd>Update the value of the attribute/option</dd>
<dt><code>-D</code>, <code>--delete</code></dt>
<dd>Delete the attribute/option</dd></dl>
<h3>Additional Options:</h3>
<dl>
<dt><code>-N</code>, <code>--node</code>=<i>value</i></dt>
<dd>Set an attribute for the named node (instead of the current one).</dd>
<dt><code>-l</code>, <code>--lifetime</code>=<i>value</i></dt>
<dd>Until when should the setting take affect. Valid values: reboot, forever</dd>
<dt><code>-i</code>, <code>--id</code>=<i>value</i></dt>
<dd>(Advanced) The ID used to identify the attribute</dd></dl>
<h2>Author</h2>
<p>Written by Andrew Beekhof</p>
