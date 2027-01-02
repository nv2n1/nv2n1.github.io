---
title: "zplug-update(1)"
name: "zplug-update"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-update/"
description: "zplug-update – Update installed packages in parallel"
---

<p>zplug-update – Update installed packages in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>zplug update [--force] [--select ["username/reponame"]]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>Update installed packages and zplug by itself.</p> <h2>OPTIONS</h2>
<p><b>--select</b></p>
<p>Choose the package that is not updated from the list and update it.</p>
<p><b>--force</b></p>
<p>Forcibly. To update as it is frozen repo without confirmation</p> <h2>EXAMPLES</h2>
<p>Update:</p>
 <pre>$ zplug update
Updating...          mollifier/zload
Updating...          stedolan/jq
Updating...          glidenote/hub-zsh-completion
Frozen repo          junegunn/fzf-bin                 (0.42s)
Frozen repo          stedolan/jq                      (0.47s)
Up-to-date           b4b4r07/http_code                (2.29s)
Up-to-date           b4b4r07/zsh-vimode-visual        (2.29s)
Up-to-date           b4b4r07/emoji-cli                (2.68s)
Up-to-date           mollifier/zload                  (2.69s)
Updated!             b4b4r07/ssh-keyreg               (2.84s)
Updated!             zsh-users/zsh-completions        (4.00s)</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>
