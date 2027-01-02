---
title: "MCE::Core::Input::Generator(3)"
name: "mce-core-input-generator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-core-input-generator/"
description: "MCE::Core::Input::Generator – Sequence of numbers (for task_id > 0)"
---

<p>MCE::Core::Input::Generator – Sequence of numbers (for task_id &gt; 0)</p> <h2>VERSION</h2>
<p>This document describes MCE::Core::Input::Generator version 1.902</p> <h2>DESCRIPTION</h2>
<p>This package provides a sequence of numbers used internally by the worker process. Distribution is divided equally among workers. This allows sequence to be configured independently among multiple user tasks.</p>
<p>There is no public API.</p> <h2>SEE ALSO</h2>
<p>The syntax for the &quot;sequence&quot; option is described in MCE::Core.</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
