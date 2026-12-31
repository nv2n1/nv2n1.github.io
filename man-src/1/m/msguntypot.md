---

title: "msguntypot(1)"
name: "msguntypot"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msguntypot/"
description: "msguntypot – update PO files when a typo is fixed in POT file"
---

<p>msguntypot – update PO files when a typo is fixed in POT file</p> <h2>SYNOPSIS</h2>
<pre><code>msguntypot -o old_pot -n new_pot pofiles ...</code></pre><h2>DESCRIPTION</h2>
<p>When you fix a trivial error which surely doesn't affect translations (e.g. a typo) in a POT file, you should unfuzzy the corresponding msgstr in the translated PO files to avoid so extra work to the translators.</p>
<p>This task is difficult and error prone when done manually, and this tool is there to help doing so correctly. You just need to provide the two versions of the POT file: before the edition and after as marked in the above synopsis, and it all becomes automatic.</p> <h2>HOW TO USE IT</h2>
<p>In short, when you discover a typo in one of your [english] message, do the following:</p>
<dl> 
<dt>- Regenerate your POT and PO files.</dt> 
<dd> <pre>  make -C po/ update-po # for message program translations
  debconf-updatepo      # for debconf translations
  po4a po4a.conf        # for po4a based documentation translations
    </pre> <p>or something else, depending on your project's building settings. You know how to make sure your POT and PO files are uptodate, don't you??</p> </dd> 
<dt>- Make a copy of your POT file.</dt> 
<dd> <pre>  cp myfile.pot myfile.pot.orig
    </pre> </dd> 
<dt>- Make a copy of all your PO files.</dt> 
<dd> <pre>  mkdir po_fridge; cp *.po po_fridge
    </pre> </dd> 
<dt>- Fix your typo.</dt> 
<dd>$EDITOR the_file_in_which_there_is_a_typo</dd> 
<dt>- Regenerate your POT and PO files.</dt> 
<dd>See above.</dd>
</dl>
<p>At this point, the typo fix fuzzied all the translations, and this unfortunate change is the only one between the PO files of your main directory and the one from the fridge. Here is how to solve this.</p>
<dl> 
<dt>- Discard fuzzy translation, restore the ones from the fridge.</dt> 
<dd> <pre>  cp po_fridge/*.po .
    </pre> </dd> 
<dt>- Manually merge the PO files with the new POT file, but taking the useless fuzzy into account.</dt> 
<dd> <pre>  msguntypot -o myfile.pot.orig -n myfile.pot *.po
    </pre> </dd> 
<dt>- Cleanups.</dt> 
<dd> <pre>  rm -rf myfile.pot.orig po_fridge
    </pre> </dd>
</dl>
<p>You're done. The typo was eradicated from msgstr of both your POT and PO files, and the PO files were not fuzzyied in the process. Your translators love you already.</p> <h2>SEE ALSO</h2>
<p>Despite its name, this tool is not part of the gettext tool suite. It is instead part of po4a. More precisely, it's a random Perl script using the fine po4a modules. For more information about po4a, please see:</p>
<p><b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 by SPI, inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
