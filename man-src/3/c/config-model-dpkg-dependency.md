---
title: "Config::Model::Dpkg::Dependency(3)"
name: "config-model-dpkg-dependency"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dpkg-dependency/"
description: "Config::Model::Dpkg::Dependency – Checks Debian dependency declarations"
---

<p>Config::Model::Dpkg::Dependency – Checks Debian dependency declarations</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model ;
 use Log::Log4perl qw(:easy) ;
 use Data::Dumper ;
 Log::Log4perl-&gt;easy_init($WARN);
 # define configuration tree object
 my $model = Config::Model-&gt;new ;
 $model -&gt;create_config_class (
    name =&gt; "MyClass",
    element =&gt; [
        Depends =&gt; {
            'type'       =&gt; 'leaf',
            'value_type' =&gt; 'uniline',
            class =&gt; 'Config::Model::Dpkg::Dependency',
        },
    ],
 ) ;
 my $inst = $model-&gt;instance(root_class_name =&gt; 'MyClass' );
 my $root = $inst-&gt;config_root ;
 $root-&gt;load( 'Depends="libc6 ( &gt;= 1.0 )"') ;
 # Connecting to qa.debian.org to check libc6 versions. Please wait ...
 # Warning in 'Depends' value 'libc6 ( &gt;= 1.0 )': unnecessary
 # versioned dependency: &gt;= 1.0. Debian has lenny-security -&gt;
 # 2.7-18lenny6; lenny -&gt; 2.7-18lenny7; squeeze-security -&gt;
 # 2.11.2-6+squeeze1; squeeze -&gt; 2.11.2-10; wheezy -&gt; 2.11.2-10; sid
 # -&gt; 2.11.2-10; sid -&gt; 2.11.2-11;</code></pre><h2>DESCRIPTION</h2>
<p>This class is derived from Config::Model::Value. Its purpose is to check the value of a Debian package dependency for the following:</p>
<ul> <li>syntax as described in http://www.debian.org/doc/debian-policy/ch-relationships.html</li> <li>Whether the version specified with &quot;&gt;&quot; or &quot;&gt;=&quot; is necessary. This module checks with Debian server whether older versions can be found in Debian old-stable or not. If no older version can be found, a warning is issued (unless the package is known or calculated to be virtual)</li> <li>Whether a Perl library is dual life. In this case the dependency is checked according to Debian Perl policy &lt;http://pkg-perl.alioth.debian.org/policy.html#debian_control_handling&gt;. Because Debian auto-build systems (buildd) will use the first available alternative, the dependency should be in the form :</li>
</ul> <ul> <li>&quot;perl (&gt;= 5.10.1) | libtest-simple-perl (&gt;= 0.88)&quot; when the required perl version is available in sid. &quot;.</li> <li>&quot;libcpan-meta-perl | perl (&gt;= 5.13.10)&quot; when the Perl version is not available in sid</li>
</ul>  <h2>Cache</h2>
<p>Queries to Debian server are cached in &quot;~/.config_model_depend_cache&quot; for about one month.</p> <h2>BUGS</h2>
<ul> <li>Dependencies containing variables (e.g. &quot;${foo}&quot;) are accepted as-is. No check are performed.</li> <li>Virtual package names are found scanning local apt cache. Hence an unknown package on your system may be a virtual package on another system.</li> <li>More advanced checks can probably be implemented. The author is open to new ideas. He's even more open to patches (with tests).</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont, ddumont [AT] cpan [DOT] org</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Value, Memoize, Memoize::Expire</p>
