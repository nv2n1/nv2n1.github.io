---
title: "llng-build-manager-files(1)"
name: "llng-build-manager-files"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llng-build-manager-files/"
description: "llng-build-manager-files – Regenerate LemonLDAP::NG Manager with plugin extensions"
---

<p>llng-build-manager-files – Regenerate LemonLDAP::NG Manager with plugin extensions</p> <h2>SYNOPSIS</h2>
<pre><code>  llng-build-manager-files [--plugins-dir=&lt;path&gt; ...] [options]</code></pre><h2>DESCRIPTION</h2>
<p>This script allows LemonLDAP::NG plugins to extend the Manager interface by adding new configuration attributes, tree nodes (for the configuration tree), and portal constants.</p>
<p>Extensions can be provided in either Perl (.pm) or JSON (.json) format and are loaded from the specified plugins directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--plugins-dir</b>=<i>path</i></dt> 
<dd>Directory containing plugin extension files (.pm or .json). Can be specified multiple times to scan several directories. If not specified or a directory doesn't exist, it is skipped with a warning.</dd> 
<dt><b>--struct-file</b>=<i>path</i></dt> 
<dd>Output path for struct.json file.</dd> 
<dt><b>--conftree-file</b>=<i>path</i></dt> 
<dd>Output path for conftree.js file.</dd> 
<dt><b>--manager-constants-file</b>=<i>path</i></dt> 
<dd>Output path for ReConstants.pm file.</dd> 
<dt><b>--manager-attributes-file</b>=<i>path</i></dt> 
<dd>Output path for Attributes.pm file.</dd> 
<dt><b>--default-values-file</b>=<i>path</i></dt> 
<dd>Output path for DefaultValues.pm file.</dd> 
<dt><b>--conf-constants-file</b>=<i>path</i></dt> 
<dd>Output path for Constants.pm file.</dd> 
<dt><b>--reverse-tree-file</b>=<i>path</i></dt> 
<dd>Output path for reverseTree.json file.</dd> 
<dt><b>--portal-constants-file</b>=<i>path</i></dt> 
<dd>Output path for portal Constants.pm file.</dd> 
<dt><b>--handler-status-constants-file</b>=<i>path</i></dt> 
<dd>Output path for StatusConstants.pm file.</dd> 
<dt><b>--lang-dir</b>=<i>path</i></dt> 
<dd>Directory containing language JSON files (e.g., en.json, fr.json). Translations from extensions will be merged into these files.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Show detailed progress information.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show help message.</dd>
</dl> <h2>EXTENSION FILE FORMAT</h2> <h3>Perl Format (.pm)</h3>
<pre>  package MyPlugin::Extension;
  sub attributes {
      return {
          myPluginEnabled =&gt; {
              type          =&gt; 'bool',
              default       =&gt; 0,
              documentation =&gt; 'Enable my plugin',
              help          =&gt; 'myplugin.html',
          },
          myPluginOption =&gt; {
              type    =&gt; 'text',
              default =&gt; 'default_value',
          },
      };
  }
  sub tree {
      return {
          insert_into =&gt; 'generalParameters/plugins',
          nodes =&gt; [
              {
                  title =&gt; 'myPluginNode',
                  help  =&gt; 'myplugin.html',
                  form  =&gt; 'simpleInputContainer',
                  nodes =&gt; ['myPluginEnabled', 'myPluginOption'],
              }
          ],
      };
  }
  sub ctrees {
      return {
          # Extend oidcRPMetaDataNode with additional options
          oidcRPMetaDataNode =&gt; {
              insert_after =&gt; 'oidcRPMetaDataMacros',
              nodes =&gt; [
                  {
                      title =&gt; 'myPluginOidcOptions',
                      form  =&gt; 'simpleInputContainer',
                      nodes =&gt; ['myPluginOidcAttr'],
                  }
              ],
          },
      };
  }
  sub constants {
      return {
          PE_MYPLUGIN_ERROR =&gt; 200,
      };
  }
  sub lang {
      return {
          myPluginEnabled =&gt; {
              en =&gt; 'Enable my plugin',
              fr =&gt; 'Activer mon plugin',
          },
          myPluginOption =&gt; {
              en =&gt; 'My plugin option',
              fr =&gt; 'Option de mon plugin',
          },
      };
  }
  1;
</pre> <h3>JSON Format (.json)</h3>
<pre>  {
    &quot;attributes&quot;: {
      &quot;myPluginEnabled&quot;: {
        &quot;type&quot;: &quot;bool&quot;,
        &quot;default&quot;: 0,
        &quot;documentation&quot;: &quot;Enable my plugin&quot;
      }
    },
    &quot;tree&quot;: {
      &quot;insert_into&quot;: &quot;generalParameters/plugins&quot;,
      &quot;nodes&quot;: [
        {
          &quot;title&quot;: &quot;myPluginNode&quot;,
          &quot;form&quot;: &quot;simpleInputContainer&quot;,
          &quot;nodes&quot;: [&quot;myPluginEnabled&quot;]
        }
      ]
    },
    &quot;ctrees&quot;: {},
    &quot;constants&quot;: {
      &quot;PE_MYPLUGIN_ERROR&quot;: 200
    },
    &quot;lang&quot;: {
      &quot;myPluginEnabled&quot;: {
        &quot;en&quot;: &quot;Enable my plugin&quot;,
        &quot;fr&quot;: &quot;Activer mon plugin&quot;
      }
    }
  }
</pre> <h2>AUTH PLUGIN DECLARATION</h2>
<p>Authentication plugins can declare themselves via the &quot;authPlugin&quot; key (top level of an extension file, alongside &quot;attributes&quot;, &quot;tree&quot;, etc.) instead of manually appending to every select list:</p>

<pre>  &quot;authPlugin&quot;: {
    &quot;k&quot;: &quot;JsonFile&quot;,
    &quot;v&quot;: &quot;JSON File (dev/test)&quot;,
    &quot;roles&quot;: [&quot;authentication&quot;, &quot;userDB&quot;]
  }
</pre>
<p>Multiple plugins may be declared as an array. Allowed roles are &quot;authentication&quot;, &quot;userDB&quot;, and &quot;passwordDB&quot;. The option is appended to the following core selects based on the declared roles:</p>
<ul> <li>&quot;authentication&quot; role: &quot;authentication&quot;, &quot;authChoiceModules&quot; (auth slot), &quot;combModules&quot;</li> <li>&quot;userDB&quot; role: &quot;userDB&quot;, &quot;authChoiceModules&quot; (userDB slot), &quot;combModules&quot;</li> <li>&quot;passwordDB&quot; role: &quot;passwordDB&quot;, &quot;authChoiceModules&quot; (password slot)</li>
</ul>
<p>Appends are deduplicated on the &quot;k&quot; key, so re-running the rebuilder or declaring the same plugin in multiple files is safe.</p> <h2>TREE INSERTION</h2>
<p>The &quot;tree&quot; and &quot;ctrees&quot; extensions support the following insertion options:</p>
<dl> 
<dt><b>insert_into</b></dt> 
<dd>Path to the target node, using &quot;/&quot; as separator (e.g., &quot;generalParameters/plugins&quot;).</dd> 
<dt><b>insert_after</b></dt> 
<dd>Insert new nodes after the node with this title.</dd> 
<dt><b>insert_before</b></dt> 
<dd>Insert new nodes before the node with this title.</dd>
</dl>
<p>If neither &quot;insert_after&quot; nor &quot;insert_before&quot; is specified, nodes are appended at the end.</p>
<p>If &quot;insert_after&quot; or &quot;insert_before&quot; refers to a sibling that does not exist in the target tree, nodes are also appended at the end and a warning is printed on stderr pointing to the offending extension file.</p> <h2>TRANSLATIONS</h2>
<p>Extensions can provide translations for their configuration keys using the &quot;lang&quot; function (Perl) or &quot;lang&quot; key (JSON). Translations are specified as a hash where keys are the translation identifiers and values are hashes mapping language codes to translated text.</p>
<p>If a translation is not provided for a specific language, the script will:</p>
<dl> 
<dt>1. Use the English (&quot;en&quot;) translation if available</dt> 
 
<dt>2. Fall back to the first available translation</dt> 

</dl>
<p>This ensures all language files get an entry even if translations are only provided for a subset of languages.</p> <h2>PORTAL CONSTANTS</h2>
<p>Plugin constants should use values &gt;= 200 to avoid conflicts with core constants. A warning is issued if a value below 200 is used.</p> <h2>EXAMPLES</h2>
<pre>  # Regenerate with plugins (uses default paths from installation)
  llng-build-manager-files --plugins-dir=/etc/lemonldap-ng/manager-overrides.d
  # Multiple plugin directories
  llng-build-manager-files \
    --plugins-dir=/etc/lemonldap-ng/manager-overrides.d \
    --plugins-dir=/usr/share/lemonldap-ng/plugins.d
  # Verbose mode
  llng-build-manager-files --plugins-dir=/etc/lemonldap-ng/manager-overrides.d -v
  # Override specific output paths (useful for testing)
  llng-build-manager-files \
    --plugins-dir=/etc/lemonldap-ng/manager-overrides.d \
    --struct-file=/custom/path/struct.json
</pre> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Manager::Build, &lt;https://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<p>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
