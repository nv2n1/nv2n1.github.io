---
title: "kconf2(1)"
name: "kconf2"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kconf2/"
description: "kconf2 – KylinSoft configuration management tool"
---

<p>kconf2 – KylinSoft configuration management tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>kconf2 COMMAND [ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>kconf2</b> is a command-line tool for managing and manipulating configuration files. It allows users to view, modify, monitor, and reset schema-based configuration items.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>help [COMMAND]</b></dt> 
<dd>Show help information. If COMMAND is specified, show detailed help for that command.  </dd> 
<dt><b>list-keys SCHEMA[:VERSION]</b></dt> 
<dd>List all keys in the specified schema.  </dd> 
<dt><b>list-children SCHEMA[:VERSION]</b></dt> 
<dd>List all child objects in the specified schema.  </dd> 
<dt><b>list-recursively SCHEMA[:VERSION]</b></dt> 
<dd>Recursively list keys and values. If no SCHEMA is given, list all keys.  </dd> 
<dt><b>range SCHEMA[:VERSION] KEY</b></dt> 
<dd>Query the range of valid values for the key.  </dd> 
<dt><b>describe SCHEMA[:VERSION] KEY</b></dt> 
<dd>Query the description of the key.  </dd> 
<dt><b>get SCHEMA[:VERSION] KEY</b></dt> 
<dd>Get the value of the key.  </dd> 
<dt><b>set SCHEMA[:VERSION] KEY VALUE</b></dt> 
<dd>Set the value of the key.  </dd> 
<dt><b>reset SCHEMA[:VERSION] KEY</b></dt> 
<dd>Reset the key's value to its default.  </dd> 
<dt><b>writable SCHEMA[:VERSION] KEY</b></dt> 
<dd>Check if the key is writable.  </dd> 
<dt><b>monitor SCHEMA[:VERSION] [KEY]</b></dt> 
<dd>Watch for changes to the KEY. If no KEY is specified, all keys in the schema are monitored. Use ^C to stop monitoring.  </dd> 
<dt><b>reload</b></dt> 
<dd>Reload configuration file, retain user configuration.  </dd> 
<dt><b>save PATH</b></dt> 
<dd>Save user configuration in target folder.  </dd> 
<dt><b>list-schemas [APP] [VERSION]</b></dt> 
<dd>List installed schemas. If APP and VERSION are specified, only list matching schemas.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>SCHEMA</i></dt> 
<dd>The name of the schema  </dd> 
<dt><i>VERSION</i></dt> 
<dd>Specify the version of the schema  </dd> 
<dt><i>KEY</i></dt> 
<dd>Key in the schema  </dd> 
<dt><i>VALUE</i></dt> 
<dd>The value to set  </dd> 
<dt><i>PATH</i></dt> 
<dd>The destination folder path  </dd> 
<dt><i>APP</i></dt> 
<dd>The name of the application  </dd>
</dl> <h2>EXAMPLES</h2>
<p>List all keys in a schema:</p> <pre>kconf2 list-keys org.example.app</pre> <p>Get a configuration value:</p> <pre>kconf2 get org.example.app:key1</pre> <p>Set a configuration value:</p> <pre>kconf2 set org.example.app:key1 newvalue</pre> <p>Monitor a specific key for changes:</p> <pre>kconf2 monitor org.example.app key1</pre> <p>Save user configuration:</p> <pre>kconf2 save /home/user/configs</pre>  <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
