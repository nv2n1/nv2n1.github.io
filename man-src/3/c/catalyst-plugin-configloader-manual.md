---
title: "Catalyst::Plugin::ConfigLoader::Manual(3)"
name: "catalyst-plugin-configloader-manual"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-configloader-manual/"
description: "Catalyst::Plugin::ConfigLoader::Manual – Guide to using the ConfigLoader plugin"
---

<p>Catalyst::Plugin::ConfigLoader::Manual – Guide to using the ConfigLoader plugin</p> <h2>BASIC USAGE</h2>
<pre>    package MyApp;
    use Catalyst qw( ConfigLoader ... );
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<ul> <li>&quot;MYAPP_CONFIG&quot; - specific config file to load for &quot;MyApp&quot;</li> <li>&quot;CATALYST_CONFIG_LOCAL_SUFFIX&quot; - global suffix for extra config files</li> <li>&quot;MYAPP_CONFIG_LOCAL_SUFFIX&quot; - suffix specifically for &quot;MyApp&quot;</li>
</ul> <h2>CONFIG FORMATS</h2> <h3>Config::General</h3>
<p><i>Extensions</i></p>
<ul> <li>cnf</li> <li>conf</li>
</ul>
<p><i>Example Config</i></p>

<pre>    name = TestApp
    &lt;Component Controller::Foo&gt;
        foo bar
    &lt;/Component&gt;
    &lt;Model Baz&gt;
        qux xyzzy
    &lt;/Model&gt;
</pre> <h3>INI</h3>
<p><i>Extensions</i></p>
<dl> 
<dt>•</dt> 
<dd>ini</dd>
</dl>
<p><i>Example Config</i></p>

<pre>    name=TestApp
    [Controller::Foo]
    foo=bar
    [Model::Baz]
    qux=xyzzy
</pre> <h3>JSON</h3>
<p><i>Extensions</i></p>
<ul> <li>jsn</li> <li>json</li>
</ul>
<p><i>Example Config</i></p>

<pre>    {
        &quot;name&quot;: &quot;TestApp&quot;,
        &quot;Controller::Foo&quot;: {
            &quot;foo&quot;: &quot;bar&quot;
        },
        &quot;Model::Baz&quot;: {
            &quot;qux&quot;: &quot;xyzzy&quot;
        }
    }
</pre> <h3>Perl</h3>
<p><i>Extensions</i></p>
<ul> <li>pl</li> <li>perl</li>
</ul>
<p><i>Example Config</i></p>

<pre>    {
        name =&gt; 'TestApp',
        'Controller::Foo' =&gt; {
            foo =&gt; 'bar'
        },
        'Model::Baz' =&gt; {
            qux =&gt; 'xyzzy'
        }
    }
</pre> <h3>XML</h3>
<p><i>Extensions</i></p>
<dl> 
<dt>•</dt> 
<dd>xml</dd>
</dl>
<p><i>Example Config</i></p>

<pre>    &lt;config&gt;
        &lt;name&gt;MyApp::CMS&lt;/name&gt;
        &lt;paths&gt;
            &lt;upload_dir&gt;/var/www/docs/myapp-cms/uploads&lt;/upload_dir&gt;
        &lt;/paths&gt;
        &lt;model name=&quot;DB&quot;&gt;
            &lt;connect_info&gt;dbi:mysql:cmsdb&lt;/connect_info&gt;
            &lt;connect_info&gt;user&lt;/connect_info&gt;
            &lt;connect_info&gt;password&lt;/connect_info&gt;
        &lt;/model&gt;
        &lt;component name=&quot;View::TT&quot;&gt;
            &lt;INCLUDE_PATH&gt;__path_to(root,templates)__&lt;/INCLUDE_PATH&gt;
            &lt;ENCODING&gt;UTF-8&lt;/ENCODING&gt;
            &lt;TRIM&gt;1&lt;/TRIM&gt;
            &lt;PRE_CHOMP&gt;2&lt;/PRE_CHOMP&gt;
            &lt;POST_CHOMP&gt;2&lt;/POST_CHOMP&gt;
        &lt;/component&gt;
    &lt;/config&gt;
</pre>
<p>Note that the name attribute for the &quot;model&quot; tag should be the relative namespace of the Catalyst model, not the absolute one. That is for &quot;MyApp::Model::Something&quot; the &quot;name&quot; attribute should be &quot;Something&quot;.</p> <h3>YAML</h3>
<p><i>Extensions</i></p>
<ul> <li>yml</li> <li>yaml</li>
</ul>
<p><i>Example Config</i></p>

<pre>    ---
    name: TestApp
    Controller::Foo:
        foo: bar
    Model::Baz:
        qux: xyzzy
</pre> <h2>COOKBOOK</h2> <h3>Configuring a Catalyst::Model::DBIC::Schema model from a YAML config</h3>
<pre>    Model::MyModel:
        schema_class: MyApp::MySchema
        connect_info:
            - dbi:SQLite:myapp.db
            - ''
            - ''
            - AutoCommit: 1
</pre> <h3>Converting your existing config to Config::General format</h3>
<p>As of Catalyst::Devel 1.07, a newly created application will use Config::General for configuration. If you wish to convert your existing config, run the following one-liner (replacing MyApp with your app's name):</p>

<pre>    perl -Ilib -MMyApp -MConfig::General -e 'Config::General-&gt;new-&gt;save_file(&quot;myapp.conf&quot;, MyApp-&gt;config);'
</pre> <h3>Using UTF-8 strings in a Config::General file</h3>
<p>If you have UTF-8 strings in your Config::General-based config file, you should add the following config information to MyApp.pm:</p>

<pre>    __PACKAGE__-&gt;config( 'Plugin::ConfigLoader' =&gt; {
        driver =&gt; {
            'General' =&gt; { -UTF8 =&gt; 1 },
        }
    } );
</pre> <h3>Using a local configuration file</h3>
<p>When ConfigLoader reads configurations, it starts by reading the configuration file for &quot;myapp&quot; with one of the supported extensions as listed above.</p>
<p>For example, A Config::General config file is <i>myapp.conf</i>.</p>
<p>If a configuration file called &quot;myapp_local&quot; exists with one of the supported file extensions, it will also be read, and values from that file will override values from the main config file.</p>
<p>A Config::General local configuration file would be called <i>myapp_local.conf</i>.</p>
<p>The &quot;local&quot; suffix can be changed. See &quot;get_config_local_suffix&quot; in Catalyst::Plugin::ConfigLoader for the details of how.</p>
<p>This is useful because it allows different people or environments to have different configuration files. A project with three developers, <i>Tom</i>, <i>Dick</i>, and <i>Harry</i> as well as a production environment can have a <i>myapp_tom.conf</i>, a <i>myapp_dick.conf</i>, a <i>myapp_harry.conf</i>, and a <i>myapp_production.conf</i>.</p>
<p>Each developer, and the web server, would set the environment variable to load their proper configuration file. All of the configurations can be stored properly in source control.</p>
<p>If there is no <i>myapp_local.ext</i> (where &quot;.ext&quot; is a supported extension), and the individual configuration files contain something required to start the application, such as the Model's data source definition, the applicaton won't start unless the environment variable is set properly.</p>
