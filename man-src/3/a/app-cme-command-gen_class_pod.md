---
title: "App::Cme::Command::gen_class_pod(3)"
name: "app-cme-command-gen_class_pod"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-gen_class_pod/"
description: "App::Cme::Command::gen_class_pod – Generates pod doc from model files"
---

<p>App::Cme::Command::gen_class_pod – Generates pod doc from model files</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code> cme gen-class-pod [ Foo ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This command scans &quot;./lib/Config/Model/models/*.d&quot; and generate pod documentation for each file found there using Config::Model::generate_doc</p>
<p>You can also pass one or more class names. &quot;gen_class_pod&quot; will write the documentation for each passed class and all other classes used by the passed classes.</p> <h2>SEE ALSO</h2>
<p>cme, Config::Model::Utils::GenClassPod</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
