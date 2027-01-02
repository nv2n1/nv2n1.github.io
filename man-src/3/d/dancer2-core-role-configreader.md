---
title: "Dancer2::Core::Role::ConfigReader(3)"
name: "dancer2-core-role-configreader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-configreader/"
description: "Dancer2::Core::Role::ConfigReader – Config reader role for Dancer2 core objects"
---

<p>Dancer2::Core::Role::ConfigReader – Config reader role for Dancer2 core objects</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This role is implemented by different config readers. A config reader creates the configuration for Dancer2 app. Config can be created by reading configuration files, from environment variables, by fetching it from a cloud service, or any other means.</p>
<p>Default config reader is &quot;Dancer2::ConfigReader::Config::Any&quot; but user can create his own config reader if he wants to replace or augment the default method of config creation. That method should implement this role.</p>
<p>The implementing module gets the following parameters during creation:</p> <h2>ATTRIBUTES</h2> <h3>environment</h3>
<p>The name of the environment used, e.g. production, development, staging.</p> <h3>location</h3>
<p>The absolute path to the directory where the server started.</p> <h3>default_config</h3>
<p>A hash ref which contains the default values.</p>
<p>These arguments are passed when the object is created by &quot;Dancer2::Core::App&quot;. ConfigReader then passes &quot;environment&quot; and &quot;location&quot; forward to every config reader class when it instantiates them. How the config reader applies them, depend on its needs.</p>
<p>Provides a &quot;config&quot; attribute that - when accessing the first time - feeds itself by finding and parsing configuration files.</p>
<p>Also provides a setting() method which is supposed to be used by externals to read/write config entries.</p> <h3>location</h3>
<p>Absolute path to the directory where the server started.</p> <h3>config_location</h3>
<p>Gets the location from the configuration. Same as &quot;$object-&gt;location&quot;.</p> <h3>environments_location</h3>
<p>Gets the directory where the environment files are stored.</p> <h3>config</h3>
<p>Returns the whole configuration.</p> <h3>environments</h3>
<p>Returns the name of the environment.</p> <h2>METHODS</h2> <h3>read_config</h3>
<p>Load the configuration. Whatever source the config comes from, files, env vars, etc.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
