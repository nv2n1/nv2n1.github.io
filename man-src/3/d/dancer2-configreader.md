---
title: "Dancer2::ConfigReader(3)"
name: "dancer2-configreader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-configreader/"
description: "Dancer2::ConfigReader – Config reader for Dancer2 App"
---

<p>Dancer2::ConfigReader – Config reader for Dancer2 App</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This class provides a &quot;config&quot; attribute which is populated by executing one or more <b>ConfigReader</b> packages.</p>
<p>The default ConfigReader used is Dancer2::ConfigReader::Config::Any.</p>
<p>Also provides a setting() method which is supposed to be used by externals to read/write config entries.</p>
<p>If more than one config reader is used, their configurations are merged in left-to-write order where the previous config items get overwritten by subsequent ones.</p>
<p>For example, assuming we are using 3 config readers, if the first config reader returns</p>

<pre>    item1: content1
    item2: content2
    item3:
        subitem1: subcontent1
        subitem2: subcontent2
        subitem3:
            subsubitem1:
                subsubcontent1
    item4:
        subitem1: subcontent1
        subitem2: subcontent2
</pre>
<p>and the second returns</p>

<pre>    item2: content9
    item3:
        subitem2: subcontent8
        subitem3:
            subsubitem1:
                subsubcontent7
        subitem4:
            subsubitem5: subsubcontent5
    item4: content4
</pre>
<p>then the final config is</p>

<pre>    item1: content1
    item2: content9
    item3:
        subitem1: subcontent1
        subitem2: subcontent8
        subitem3:
            subsubitem1:
                subsubcontent7
        subitem4:
            subsubitem5: subsubcontent5
    item4: content4
</pre>
<p>The default <b>ConfigReader</b> is &quot;Dancer2::ConfigReader::Config::Any&quot;.</p> <h3>Configuring the ConfigReaders via DANCER_CONFIG_READERS</h3>
<p>You can control which <b>ConfigReader</b> class or classes to use to create the config via the &quot;DANCER_CONFIG_READERS&quot; environment.</p>

<pre>    DANCER_CONFIG_READERS='Dancer2::ConfigReader::Config::Any,Dancer2::ConfigReader::CustomConfig'
</pre>
<p>If you want several, separate them with a comma (&quot;,&quot;).</p> <h3>Bootstrapping the ConfigReaders via &quot;additional_config_readers&quot;</h3>
<p>If the key &quot;additional_config_readers&quot; is found in one in one or more of the configurations provided by the ConfigReaders, it'll be instantiated and added to the list of configurations to merge. This way you can, for example, create a basic <i>config.yml</i> that is</p>

<pre>    additional_config_readers:
        - Dancer2::ConfigReader::SQLite:
            path: /path/to/sqlite.db
            table: config
</pre>
<p>The default ConfigReader Dancer2::ConfigReader::Config::Any will pick that file and proceed to instantiate &quot;Dancer2::ConfigReader::SQLite&quot; with the provided parameters.</p>
<p>&quot;additional_config_readers&quot; can take one or a list of reader configurations, which can be either the name of the ConfigReader's class, or the key/value pair of the class name and its constructor's arguments.</p> <h3>Creating your own custom <b>ConfigReader</b> classes.</h3>
<p>Here's an example extending class &quot;Dancer2::ConfigReader::Config::Any&quot;.</p>

<pre>    package Dancer2::ConfigReader::FileExtended;
    use Moo;
    extends 'Dancer2::ConfigReader::Config::Any';
    has name =&gt; (
        is      =&gt; 'ro',
        default =&gt; sub {'FileExtended'},
    );
    around read_config =&gt; sub {
        my ($orig, $self) = @_;
        my $config = $orig-&gt;($self, @_);
        $config-&gt;{'dummy'}-&gt;{'item'} = 123;
        return $config;
    };
</pre>
<p>Another (more complex) example is in class &quot;Dancer2::ConfigReader::Config::Any&quot;.</p> <h2>ATTRIBUTES</h2> <h3>location</h3>
<p>Absolute path to the directory where the server started.</p> <h3>config_location</h3>
<p>Gets the location from the configuration. Same as &quot;$object-&gt;location&quot;.</p> <h3>environments_location</h3>
<p>Gets the directory where the environment files are stored.</p> <h3>config</h3>
<p>Returns the whole configuration. This must not be used directly. Instead, use this via &quot;Dancer2::Core::Role::HasConfig&quot; role which manages configuration after it is created.</p> <h3>environment</h3>
<p>Returns the name of the environment.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
