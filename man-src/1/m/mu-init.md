---
title: "mu-init(1)"
name: "mu-init"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-init/"
description: "mu-init – initialize the mu message database"
---

<p>mu-init – initialize the <b>mu</b> message database</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] init [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mu init</b> is the subcommand for setting up the <b>mu</b> message database. After <b>mu init</b> has completed, you can run <b>mu index</b>.</p> <h2>INIT OPTIONS</h2> <h3>-m, --maildir <i>maildir</i></h3>
<p>Use <i>maildir</i> as the root-maildir.</p>

<p>By default, <b>mu</b> uses the <b>MAILDIR</b> environment to find the root-maildir. If it is not set, it uses <i>~/Maildir</i> if it is an existing directory. If neither of those can be used, the <b>--maildir</b> option is required; it must be an absolute path (but ~/<b> expansion is performed).</b></p> <h3>--personal-address <i>email-address-or-regex</i></h3>
<p>Specifies that some e-mail address is a <i>personal</i> address. The option can be used multiple times, to specify all your addresses.</p>

<p>Any message in which at least one of the contact fields matches a personal address, is considered a `personal' message; this can then be used for filtering in <b>mu-find</b>(1), <b>mu-cfind</b>(1) and <b>mu4e</b>, e.g. to filter-out mailing list messages.</p>

<p><i>email-address-or-regex</i> can be either a plain e-mail address (such as <b>foo@example.com</b>), or a basic PCRE regular-expression (see <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) for details), wrapped in <b>/</b> (such as <i>/foo-.*@example\.com/</i>). Depending on your shell, the argument may need to be quoted.</p>

<p>A note of warning for <b>mu4e</b> users: any regular-expressions used with <i>--with-address</i> are also used by <b>mu4e</b>. Unfortunately, PCRE regular expressions are <b>not</b> generally compatible with Emacs regular expressions. For instance, <b>(foo|bar)</b> in PCRE syntax has <b></b> as its Emacs equivalent.</p>

<p>The good news is that <b>mu4e</b> can automatically translate the regular-expressions, if you allow it to, by installing the <b>pcre2el</b> Elisp package. See the <b>mu4e</b> documentation for further details.</p> <h3>--my-address <i>email-address-or-regex</i></h3>
<p>Obsolete alias for --personal-address<i></i></p> <h3>--ignored-address <i>email-address-or-regex</i></h3>
<p>Specifies that some e-mail address is to be ignored from the contacts-cache (the option can be used multiple times). Such addresses then cannot be found with <b>mu-cfind</b>(1) or in the Mu4e contacts cache.</p>

<p><i>my-email-address</i> can be either a plain e-mail address or a regexp, just like for the <b>--personal-address</b> option.</p> <h3>--max-message-size <i>size</i></h3>
<p>Specifies the maximum size for an e-mail message. Usually, the default of 100000000 bytes should be fine.</p> <h3>--batch-size <i>size</i></h3>
<p>The number of changes after which they are committed to the database; decreasing the value reduces the memory requirements, at the cost of make indexing substantially slower. Usually, the default of 250000 should be fine.</p>

<p>Batch-size 0 is interpreted as `use the default'.</p> <h3>--support-ngrams</h3>
<p>Whether to enable support for using ngrams in indexing and query parsing; this can be useful for languages without explicit word breaks, such as Chinese/Japanese/Korean. See <b>NGRAM SUPPORT</b> below for details.</p> <h3>--reinit</h3>
<p>Reinitialize the database from an earlier version; that is, create a new empty database with the existing settings. This cannot be combined with the other <b>init</b> options.</p>

<p>When you have <i>labels</i> defined for messages in your database, <b>mu</b> automatically exports those to file for importing later. See <b>RESTORING LABELS</b> below.</p> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>NGRAM SUPPORT</h2>
<p><b>mu</b>'s underlying Xapian database supports `ngrams', which improve searching for languages/scripts that do not have explicit word breaks, such as Chinese, Japanese and Korean. It is fairly intrusive, and influences both indexing and query-parsing; it is not enabled by default, and is recommended only if you need to search for messages written in such languages.</p>

<p>When enabled, <b>mu</b> automatically uses ngrams automatically. Xapian environment variables such as <b>XAPIAN_CJK_NGRAM</b> are ignored.</p> <h2>EXIT CODE</h2>
<p>This command returns 0 upon successful completion, or a non-zero exit code otherwise.</p>

<dl> 
<dt>0.</dt> 
<dd>success</dd> 
<dt>2.</dt> 
<dd>no matches found. Try a different query</dd> 
<dt>11.</dt> 
<dd>database schema mismatch. You need to re-initialize <b>mu</b>, see <b>mu-init</b>(1)</dd> 
<dt>19.</dt> 
<dd>failed to acquire lock. Some other program has exclusive access to the <b>mu</b> database</dd> 
<dt>99.</dt> 
<dd>caught an exception</dd>
</dl> <h2>RESTORING LABELS</h2>
<p>When you have any <i>labels</i> defined for your database, <b>mu</b> automatically exports those to a file in the <b>mu</b> cache directory; you see this in the --init<b> output.</b></p>
 <pre>$ mu init --reinit
exported labels to: /home/user/.cache/mu/mu-export-2025-08-16-13:43:27.txt
</pre> 
<p>You can restore those labels <i>after</i> re-indexing, e.g.,</p> <pre>$ mu label import /home/user/.cache/mu/mu-export-2025-08-16-13:43:27.txt
</pre> 
<p>Please see <b>mu-labels</b>(1) for further details.</p> <h2>EXAMPLE</h2> <pre>$ mu init --maildir=~/Maildir --my-address=alice@example.com --my-address=bob@example.com --ignored-address='/.*reply.*/'
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu-index</b>(1), <b>mu-find</b>(1), <b>mu-labels</b>(1), <b>mu-cfind</b>(1), <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3)</p>
