---
title: "aa-easyprof(8)"
name: "aa-easyprof"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-easyprof/"
description: "aa-easyprof – AppArmor profile generation made easy."
---

<p>aa-easyprof – AppArmor profile generation made easy.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-easyprof [option] &lt;path to binary&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-easyprof</b> provides an easy to use interface for AppArmor policy generation. <b>aa-easyprof</b> supports the use of templates and policy groups to quickly profile an application. Please note that while this tool can help with policy generation, its utility is dependent on the quality of the templates, policy groups and abstractions used. Also, this tool may create policy which is less restricted than creating policy by hand or with <b>aa-genprof</b> and <b>aa-logprof</b>.</p> <h2>OPTIONS</h2>
<p><b>aa-easyprof</b> accepts the following arguments:</p>
<dl> 
<dt>-t TEMPLATE, --template=TEMPLATE</dt> 
<dd>Specify which template to use. May specify either a system template from /usr/share/apparmor/easyprof/templates or a filename for the template to use. If not specified, use /usr/share/apparmor/easyprof/templates/default.</dd> 
<dt>-p POLICYGROUPS, --policy-groups=POLICYGROUPS</dt> 
<dd>Specify POLICY as a comma-separated list of policy groups. See --list-templates for supported policy groups. The available policy groups are in /usr/share/apparmor/easyprof/policy. Policy groups are simply groupings of AppArmor rules or policies. They are similar to AppArmor abstractions, but usually encompass more policy rules.</dd> 
<dt>--parser PATH</dt> 
<dd>Specify the PATH of the apparmor_parser binary to use when verifying policy. If this option is not specified, aa-easyprof will attempt to locate the path starting with /sbin/apparmor_parser.</dd> 
<dt>-a ABSTRACTIONS, --abstractions=ABSTRACTIONS</dt> 
<dd>Specify ABSTRACTIONS as a comma-separated list of AppArmor abstractions. It is usually recommended you use policy groups instead, but this is provided as a convenience. AppArmor abstractions are located in /etc/apparmor.d/abstractions. See <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5) for details.</dd> 
<dt>-b PATH, --base=PATH</dt> 
<dd>Set the base PATH for resolving abstractions specified by --abstractions. See the same option in <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8) for details.</dd> 
<dt>-I PATH, --Include=PATH</dt> 
<dd>Add PATH to the search paths used for resolving abstractions specified by --abstractions. See the same option in <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8) for details.</dd> 
<dt>-r PATH, --read-path=PATH</dt> 
<dd>Specify a PATH to allow owner reads. May be specified multiple times. If the PATH ends in a '/', then PATH is treated as a directory and reads are allowed to all files under this directory. Can optionally use '/*' at the end of the PATH to only allow reads to files directly in PATH.</dd> 
<dt>-w PATH, --write-dir=PATH</dt> 
<dd>Like --read-path but also allow owner writes in additions to reads.</dd> 
<dt>-n NAME, --name=NAME</dt> 
<dd>Specify NAME of policy. If not specified, NAME is set to the name of the binary. The NAME of the policy is typically only used for profile meta data and does not specify the AppArmor profile name.</dd> 
<dt>--profile-name=PROFILENAME</dt> 
<dd>Specify the AppArmor profile name. When set, uses 'profile PROFILENAME' in the profile. When set and specifying a binary, uses 'profile PROFILENAME BINARY' in the profile. If not set, the binary will be used as the profile name and profile attachment.</dd> 
<dt>--template-var=&quot;@{VAR}=VALUE&quot;</dt> 
<dd>Set VAR to VALUE in the resulting policy. This typically only makes sense if the specified template uses this value. May be specified multiple times.</dd> 
<dt>--list-templates</dt> 
<dd>List available templates.</dd> 
<dt>--show-template</dt> 
<dd>Display template specified with --template.</dd> 
<dt>--templates-dir=PATH</dt> 
<dd>Use PATH instead of system templates directory.</dd> 
<dt>--include-templates-dir=PATH</dt> 
<dd>Include PATH when searching for templates in addition to the system templates directory (or the one specified with --templates-dir). System templates will match before those in PATH.</dd> 
<dt>--list-policy-groups</dt> 
<dd>List available policy groups.</dd> 
<dt>--show-policy-group</dt> 
<dd>Display policy groups specified with --policy-groups.</dd> 
<dt>--policy-groups-dir=PATH</dt> 
<dd>Use PATH instead of system policy-groups directory.</dd> 
<dt>--include-policy-groups-dir=PATH</dt> 
<dd>Include PATH when searching for policy groups in addition to the system policy-groups directory (or the one specified with --policy-groups-dir). System policy-groups will match before those in PATH.</dd> 
<dt>--policy-version=VERSION</dt> 
<dd>Must be used with --policy-vendor and is used to specify the version of policy groups and templates. When specified, <b>aa-easyprof</b> looks for the subdirectory VENDOR/VERSION within the policy-groups and templates directory. The specified version must be a positive decimal number compatible with the JSON Number type. Eg, when using:  <pre>    $ aa-easyprof --templates-dir=/usr/share/apparmor/easyprof/templates \
                  --policy-groups-dir=/usr/share/apparmor/easyprof/policygroups \
                  --policy-vendor=&quot;foo&quot; \
                  --policy-version=1.0
    </pre> <p>Then /usr/share/apparmor/easyprof/templates/foo/1.0 will be searched for templates and /usr/share/apparmor/easyprof/policygroups/foo/1.0 for policy groups.</p> </dd> 
<dt>--policy-vendor=VENDOR</dt> 
<dd>Must be used with --policy-version and is used to specify the vendor for policy groups and templates. See --policy-version for more information.</dd> 
<dt>--author</dt> 
<dd>Specify author of the policy.</dd> 
<dt>--copyright</dt> 
<dd>Specify copyright of the policy.</dd> 
<dt>--comment</dt> 
<dd>Specify comment for the policy.</dd> 
<dt>-m MANIFEST, --manifest=MANIFEST</dt> 
<dd><b>aa-easyprof</b> also supports using a JSON manifest file for specifying options related to policy. Unlike command line arguments, the JSON file may specify multiple profiles. The structure of the JSON is:  <pre>  {
    &quot;security&quot;: {
      &quot;profiles&quot;: {
        &quot;&lt;profile name 1&gt;&quot;: {
          ... attributes specific to this profile ...
        },
        &quot;&lt;profile name 2&gt;&quot;: {
          ...
        }
      }
    }
  }
    </pre> <p>Each profile JSON object (ie, everything under a profile name) may specify any fields related to policy. The &quot;security&quot; JSON container object is optional and may be omitted. An example manifest file demonstrating all fields is:</p>  <pre>  {
    &quot;security&quot;: {
      &quot;profiles&quot;: {
        &quot;com.example.foo&quot;: {
          &quot;abstractions&quot;: [
            &quot;audio&quot;,
            &quot;gnome&quot;
          ],
          &quot;author&quot;: &quot;Your Name&quot;,
          &quot;binary&quot;: &quot;/opt/foo/**&quot;,
          &quot;comment&quot;: &quot;Unstructured single-line comment&quot;,
          &quot;copyright&quot;: &quot;Unstructured single-line copyright statement&quot;,
          &quot;name&quot;: &quot;My Foo App&quot;,
          &quot;policy_groups&quot;: [
            &quot;networking&quot;,
            &quot;user-application&quot;
          ],
          &quot;policy_vendor&quot;: &quot;somevendor&quot;,
          &quot;policy_version&quot;: 1.0,
          &quot;read_path&quot;: [
            &quot;/tmp/foo_r&quot;,
            &quot;/tmp/bar_r/&quot;
          ],
          &quot;template&quot;: &quot;user-application&quot;,
          &quot;template_variables&quot;: {
            &quot;APPNAME&quot;: &quot;foo&quot;,
            &quot;VAR1&quot;: &quot;bar&quot;,
            &quot;VAR2&quot;: &quot;baz&quot;
          },
          &quot;write_path&quot;: [
            &quot;/tmp/foo_w&quot;,
            &quot;/tmp/bar_w/&quot;
          ]
        }
      }
    }
  }
    </pre> <p>A manifest file does not have to include all the fields. Eg, a manifest file for an Ubuntu SDK application might be:</p>  <pre>  {
    &quot;security&quot;: {
      &quot;profiles&quot;: {
        &quot;com.ubuntu.developer.myusername.MyCoolApp&quot;: {
          &quot;policy_groups&quot;: [
            &quot;networking&quot;,
            &quot;online-accounts&quot;
          ],
          &quot;policy_vendor&quot;: &quot;ubuntu&quot;,
          &quot;policy_version&quot;: 1.0,
          &quot;template&quot;: &quot;ubuntu-sdk&quot;,
          &quot;template_variables&quot;: {
            &quot;APPNAME&quot;: &quot;MyCoolApp&quot;,
            &quot;APPVERSION&quot;: &quot;0.1.2&quot;
          }
        }
      }
    }
  }
    </pre> </dd> 
<dt>--verify-manifest</dt> 
<dd>When used with --manifest, warn about potentially unsafe definitions in the manifest file.</dd> 
<dt>--output-format=FORMAT</dt> 
<dd>Specify either <b>text</b> (default if unspecified) for AppArmor policy output or <b>json</b> for JSON manifest format.</dd> 
<dt>--output-directory=DIR</dt> 
<dd>Specify output directory for profile. If unspecified, policy is sent to stdout.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example usage for a program named 'foo' which is installed in /opt/foo:</p>

<pre>    $ aa-easyprof --template=user-application --template-var=&quot;@{APPNAME}=foo&quot; \
                  --policy-groups=opt-application,user-application \
                  /opt/foo/bin/FooApp
</pre>
<p>When using a manifest file:</p>

<pre>    $ aa-easyprof --manifest=manifest.json
</pre>
<p>To output a manifest file based on aa-easyprof arguments:</p>

<pre>    $ aa-easyprof --output-format=json \
                  --author=&quot;Your Name&quot; \
                  --comment=&quot;Unstructured single-line comment&quot; \
                  --copyright=&quot;Unstructured single-line copyright statement&quot; \
                  --name=&quot;My Foo App&quot; \
                  --profile-name=&quot;com.example.foo&quot; \
                  --template=&quot;user-application&quot; \
                  --policy-groups=&quot;user-application,networking&quot; \
                  --abstractions=&quot;audio,gnome&quot; \
                  --read-path=&quot;/tmp/foo_r&quot; \
                  --read-path=&quot;/tmp/bar_r/&quot; \
                  --write-path=&quot;/tmp/foo_w&quot; \
                  --write-path=/tmp/bar_w/ \
                  --template-var=&quot;@{APPNAME}=foo&quot; \
                  --template-var=&quot;@{VAR1}=bar&quot; \
                  --template-var=&quot;@{VAR2}=baz&quot; \
                  &quot;/opt/foo/**&quot;
</pre> <h2>BUGS</h2>
<p>If you find any additional bugs, please report them to GitLab at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7) <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5)</p>
