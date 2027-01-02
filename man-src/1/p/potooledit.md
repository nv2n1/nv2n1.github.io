---
title: "potooledit(1)"
name: "potooledit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-potooledit/"
description: "poedit – program to aid editing gettext po files"
---

<p>poedit – program to aid editing gettext po files</p> <h2>SYNOPSIS</h2>
<p>poedit [-a] [-p] [-n] &lt;file.po&gt;</p><p>potooledit [-a] [-p] [-n] &lt;file.po&gt;</p><h2>DESCRIPTION</h2>
<p><b>poedit</b> is a shell script, which uses <b>potool</b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) and your favourite editor to help you edit gettext po files.</p>
<p>It first retrieves only the untranslated entries from the file (or, if <b>-a</b> is specified, reorders the entries so that the translated ones are grouped separately from the untranslated ones) and puts them into a temporary file. Then recodes the file to the charmap of your current locale, and runs your favourite editor on the temporary file so you can add new translations. After you have finished, it recodes the file back to the original charset and merges the new translations back into the original file.</p>
<p><b>poedit</b> is also known as <b>potooledit</b> on Debian systems, to avoid a name clash with an unrelated program of the same name.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>causes poedit to include already translated entries as well in the temporary file for editing (they are grouped separately, though). <br/> Without this option, only the untranslated entries (and the file header) are presented for editing.</dd> 
<dt><b>-p</b></dt> 
<dd>causes poedit to keep the formatting of the file intact. Without this option, all strings will be re-wrapped at newlines or word boundaries to fit in 80 columns.</dd> 
<dt><b>-n</b></dt> 
<dd>causes poedit not to do <i>any</i> charset recoding before nor after editing the file. <br/> You should only use this option if you know what you are doing. Be particularly careful when using this option (without <b>-a</b>) on files that are in an encoding incompatible with your locale's charmap. In that case, the intermediate file to be edited will probably only contain ASCII characters, which means your editor will be free to interpret this as your default locale encoding. This in turn, will make the file invalid when it is merged together with the already translated messages. See Debian bug #297074 for an example of this happening.</dd>
</dl> <h2>CAVEATS</h2>
<p>By default, the program re-wraps lines in all strings in the edited file. See the <b>-p</b> option.</p> <h2>SEE ALSO</h2>
<p><b>potool</b>(1), <b>postats</b>(1), <b>locale charmap</b>(1), <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Poedit was written by Zbigniew Chyla and is now being maintained by Marcin Owsiany &lt;porridge@debian.org&gt;.</p>
