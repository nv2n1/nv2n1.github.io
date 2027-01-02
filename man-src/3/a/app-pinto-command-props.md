---
title: "App::Pinto::Command::props(3)"
name: "app-pinto-command-props"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-props/"
description: "App::Pinto::Command::props – show or set stack properties"
---

<p>App::Pinto::Command::props – show or set stack properties</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT props [OPTIONS] [STACK]</code></pre><h2>DESCRIPTION</h2>
<p>This command shows or sets stack configuration properties. If the &quot;--properties&quot; option is given, then the properties will be set. If the &quot;--properties&quot; option is not given, then properties will just be shown.</p> <h2>COMMAND ARGUMENTS</h2>
<p>If the &quot;STACK&quot; argument is given, then the properties for that stack will be set/shown. If the &quot;STACK&quot; argument is not given, then properties for the default stack will be set/shown.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--format=FORMAT_SPECIFICATION</dt> 
<dd>Format the output using &quot;printf&quot;-style placeholders. This only matters when showing properties. Valid placeholders are:  <pre>  Placeholder    Meaning
  -----------------------------------------------------------------------------
  %p             Property name
  %v             Package value
    </pre> </dd> 
<dt>--properties name=value</dt> 
 
<dt>--prop name=value</dt> 
 
<dt>-P name=value</dt> 
<dd>Specifies property names and values. You can repeat this option to set multiple properties. If the property with that name does not already exist, it will be created. Property names must be alphanumeric plus hyphens and underscores, and will be forced to lower case. Setting a property to an empty string will cause it to be deleted. <p>Properties starting with the prefix &quot;pinto-&quot; are reserved for internal use, SO DO NOT CREATE OR CHANGE THEM.</p> </dd>
</dl> <h2>SUPPORTED PROPERTIES</h2>
<p>The following properties are supported for each stack:</p>
<dl> 
<dt>description</dt> 
<dd>A description of the stack, usually to inform users of the application and/or environment that the stack is intended for. For a new stack, defaults to &quot;The STACK_NAME stack&quot;. For a copied stack, defaults to &quot;Copy of stack STACK_NAME&quot;.</dd> 
<dt>target_perl_version</dt> 
<dd>The version of perl that this stack is targeted at. This is used to determine whether a particular package is satisfied by the perl core and therefore does not need to be added to the stack. <p>It must be a version string or number for an existing perl release, and cannot be later than the latest version specified in your Module::CoreList. To target even newer perls, just install the latest version of Module::CoreList. Remember that Pinto is often installed as a stand-alone application, so you will need to update Pinto's copy of Module::CoreList - for example:</p>  <pre> cpanm -L /opt/local/pinto/ Module::CoreList
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
