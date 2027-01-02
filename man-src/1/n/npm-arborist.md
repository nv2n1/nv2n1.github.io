---
title: "npm-arborist(1)"
name: "npm-arborist"
section: "1"
letter: "n"
url: "/docs/linux/man/1-npm-arborist/"
description: "index.js – the npm tree doctor"
---

<p>index.js – the npm tree doctor</p> <h2>DESCRIPTION</h2>
<p>Arborist - the npm tree doctor</p>
<p>Version: 9.7.0</p>
<p>Error: command 'undefined' does not exist.</p>
<p># USAGE</p>
<dl> 
 
<dd>arborist &lt;cmd&gt; [path] [options...]</dd>
</dl>
<p># COMMANDS</p>
<dl> 
 
<dd>* reify: reify ideal tree to node_modules (install, update, rm, ...) * prune: prune the ideal tree and reify (like npm prune) * ideal: generate and print the ideal tree * actual: read and print the actual tree in node_modules * virtual: read and print the virtual tree in the local shrinkwrap file * shrinkwrap: load a local shrinkwrap and print its data * audit: perform a security audit on project dependencies * funding: query funding information in the local package tree. A second</dd> 
 
<dd>positional argument after the path name can limit to a package name.</dd>
</dl>
<dl> 
<dt>* license: query license information in the local package tree.</dt> 
<dd>A second</dd>
<dd>positional argument after the path name can limit to a license type.</dd> 
 
<dd>* help: print this text * version: print the version</dd></dl>
<p># OPTIONS</p>
<dl> 
<dt>Most npm options are supported, but in camelCase rather than css-case.</dt> 
<dd>For</dd>
<dd>example, instead of '--dry-run', use '--dryRun'.</dd> 
 
<dd>Additionally:</dd> 
 
<dd>* <b>--loglevel</b>=<i>warn</i>|--quiet will suppress the printing of package trees * <b>--logfile</b> &lt;file|bool&gt; will output logs to a file * <b>--timing</b> will show timing information * Instead of 'npm install &lt;pkg&gt;', use 'arborist reify <b>--add=</b>&lt;pkg&gt;'.</dd> 
 
<dd>The '--add=&lt;pkg&gt;' option can be specified multiple times.</dd> 
 
<dd>* Instead of 'npm rm &lt;pkg&gt;', use 'arborist reify <b>--rm=</b>&lt;pkg&gt;'.</dd> 
 
<dd>The '--rm=&lt;pkg&gt;' option can be specified multiple times.</dd> 
 
<dd>* Instead of 'npm update', use 'arborist reify <b>--update-all</b>'. * 'npm audit fix' is 'arborist audit <b>--fix</b>'</dd></dl>
