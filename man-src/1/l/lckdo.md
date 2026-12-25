---

title: "lckdo(1)"
name: "lckdo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lckdo/"
description: "lckdo – run a program with a lock held"
---

<p>lckdo – run a program with a lock held</p> <h2>SYNOPSIS</h2>
<pre><code>lckdo [options] {lockfile} {program} [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>lckdo</b> runs a program with a lock held, in order to prevent multiple processes from running in parallel. Use just like <b>nice</b> or <b>nohup</b>.</p>
<p>Now that util-linux contains a similar command named <b>flock</b>, lckdo is deprecated, and will be removed from some future version of moreutils.</p> <h2>OPTIONS</h2>
<p><b>-w</b></p>
<p>If the lock is already held by another process, wait for it to complete instead of failing immediately.</p>
<p><b>-W {sec}</b></p>
<p>The same as -w but wait not more than sec seconds.</p>
<p><b>-e</b></p>
<p>Execute the program directly without forking and waiting (keeps an extra file descriptor open).</p>
<p><b>-E {nnn}</b></p>
<p>Set the file descriptor number to keep open when exec()ing (implies -e).</p>
<p><b>-n</b></p>
<p>Do not create the lock file if it does not exist.</p>
<p><b>-q</b></p>
<p>Produce no output if lock is already held.</p>
<p><b>-s</b></p>
<p>Lock in shared (read) mode.</p>
<p><b>-x</b></p>
<p>Lock in exclusive (write) mode (default).</p>
<p><b>-t</b></p>
<p>Test for lock existence.</p> <h2>EXIT STATUS</h2>
<p>If the lock was successfully acquired, the return value is that of the program invoked by <b>lckdo</b>. If the lock couldn't be acquired, EX_TEMPFAIL is returned. If there was a problem opening/creating or locking the lock file, EX_CANTCREAT or EX_OSERR will be returned.</p> <h2>AUTHOR</h2>
<p>Michael Tokarev</p>
