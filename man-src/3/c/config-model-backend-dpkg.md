---
title: "Config::Model::Backend::Dpkg(3)"
name: "config-model-backend-dpkg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-backend-dpkg/"
description: "Config::Model::Backend::Dpkg – Read and write config as plain file"
---

<p>Config::Model::Backend::Dpkg – Read and write config as plain file</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Model;
 use Log::Log4perl qw(:easy);
 Log::Log4perl-&gt;easy_init($WARN);
 my $model = Config::Model-&gt;new;
 my $inst = $model-&gt;create_config_class(
    name =&gt; "WithDpkg",
    element =&gt; [
        [qw/source new/] =&gt; { qw/type leaf value_type uniline/ },
    ],
    rw_config  =&gt; {
            backend =&gt; 'Dpkg',
            config_dir =&gt; 'debian',
    },
 );
 my $inst = $model-&gt;instance(root_class_name =&gt; 'WithDpkg' );
 my $root = $inst-&gt;config_root ;
 $root-&gt;load('source=foo new=yes' );
 $inst-&gt;write_back ;</code></pre><p>Now "debian" directory will contain 2 files: "source" and "new" with "foo" and "yes" inside.</p><h2>DESCRIPTION</h2>
<p>This module is used directly by Config::Model to read or write the content of a Debian package files. Each element of the Dpkg node is written in a plain file.</p>
<p>This module supports currently only leaf and list elements. In the case of &quot;list&quot; element, each line of the file is a value of the list.</p>
<p>This class is based on Config::Model::Backend::PlainFile and overrides reading of files in &quot;debian/patches&quot; and &quot;debian/*install&quot; files.</p> <h2>Methods</h2>
<p>See Config::Model::Backend::PlainFile.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, (dod at debian dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::BackendMgr, Config::Model::Backend::Any, Config::Model::Backend::PlainFile,</p>
