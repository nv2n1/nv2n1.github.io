---
title: "UR::Namespace::Command::Base(3)"
name: "ur-namespace-command-base"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-namespace-command-base/"
description: "UR::Namespace::Command – Top-level Command module for the UR namespace commands"
---

<p>UR::Namespace::Command – Top-level Command module for the UR namespace commands</p> <h2>DESCRIPTION</h2>
<p>This class is the parent class for all the namespace-manipluation command modules, and the root for command handling behind the 'ur' command-line script.</p>
<p>There are several sub-commands for manipluating a namespace's metadata.</p>
<dl> 
<dt>browser</dt> 
<dd>Start a lightweight web server for viewing class and schema information</dd> 
<dt>commit</dt> 
<dd>Update data source schemas based on the current class structure</dd> 
<dt>define</dt> 
<dd>Define metadata instances such as classes, data sources or namespaces</dd> 
<dt>describe</dt> 
<dd>Get detailed information about a class</dd> 
<dt>diff</dt> 
<dd>Show a diff for various kinds of other ur commands.</dd> 
<dt>info</dt> 
<dd>Show brief information about class or schema metadata</dd> 
<dt>list</dt> 
<dd>List various types of things</dd> 
<dt>redescribe</dt> 
<dd>Outputs class description(s) formatted to the latest standard</dd> 
<dt>rename</dt> 
<dd>Rename logical schema elements.</dd> 
<dt>rewrite</dt> 
<dd>Rewrites class descriptions headers to normalize manual changes.</dd> 
<dt>test</dt> 
<dd>Sub-commands related to testing</dd> 
<dt>update</dt> 
<dd>Update metadata based on external data sources</dd>
</dl>
<p>Some of these commands have sub-commands of their own. You can get more detailed information by typing 'ur &lt;command&gt; --help' at the command line.</p> <h2>SEE ALSO</h2>
<p>Command, UR, UR::Namespace</p>
