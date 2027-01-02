---
title: "zplug-status(1)"
name: "zplug-status"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-status/"
description: "zplug-status – Check if the remote repositories are up to date"
---

<p>zplug-status – Check if the remote repositories are up to date</p> <h2>SYNOPSIS</h2>
<pre><code>zplug status [--select] ["username/reponame"]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>Check if the remote repositories are up to date.</p> <h2>OPTIONS</h2>
<p><b>--verbose</b></p>
<p>Be verbose.</p> <h2>EXAMPLES</h2>
<p>Check if the package is up to date:</p>
 <pre>$ zplug status
Fetching the status of packages ...
Packages with from:´local´ are skipped.
===
b4b4r07/emoji-cli                       (up to date) ´https://github.com/b4b4r07/emoji-cli.git´
b4b4r07/zsh-vimode-visual               (up to date) ´https://github.com/b4b4r07/zsh-vimode-visual.git´
b4b4r07/http_code                       (up to date) ´https://github.com/b4b4r07/http_code.git´
b4b4r07/zsh-gomi                        (up to date) ´https://github.com/b4b4r07/zsh-gomi.git´
zplug/zplug                           (local out of date) ´https://github.com/zplug/zplug.git´
so-fancy/diff-so-fancy                  (local out of date) ´https://github.com/so-fancy/diff-so-fancy.git´
zsh-users/zaw                           (up to date) ´https://github.com/zsh-users/zaw.git´
stedolan/jq                             (up to date) ´https://github.com/stedolan/jq/releases´
peco/peco                               (up to date) ´https://github.com/peco/peco/releases´
junegunn/fzf-bin                        (local out of date) ´https://github.com/junegunn/fzf-bin/releases´
b4b4r07/zgit                            (up to date) ´https://github.com/b4b4r07/zgit.git´
Jxck/dotfiles                           (local out of date) ´https://github.com/Jxck/dotfiles.git´
mrowa44/emojify                         (up to date) ´https://github.com/mrowa44/emojify.git´
===
Finished 6.323036</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>
