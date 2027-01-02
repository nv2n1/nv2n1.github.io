---
title: "dpo-apply-compendium(1)"
name: "dpo-apply-compendium"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpo-apply-compendium/"
description: "dpo-tools – set of shell scripts that can aid in the translation of podebconf files"
---

<p><b>dpo-tools </b>- set of shell scripts that can aid in the translation of podebconf files <b></b></p> <h2>DESCRIPTION</h2>
<p>dpo-tools is a set of shell scripts that can aid in the translation of Debian's podebconf files.</p>
<p>dpo-tools does not dictate any rule of how translations should be done, it just tries to reflect the conventions used in the mailing list debian-l10n-portuguese@lists.debian.org list.</p> <h2>SCRIPTS</h2>
<p>The scripts are as follows:</p>
<p>dpo-get-templates: downloads a templates.pot file from the podebconf templates repository.</p>
<p>dpo-init-po: creates and initializes a podebconf file from a file templates.</p>
<p>dpo-apply-templates: updates a podebconf file with a new version of your templates file.</p>
<p>dpo-apply-compendium: updates a odebconf file with strings already translated, from a compendium file.</p>
<p>dpo-check: verifies if the podebconf file is well formed.</p>
<p>dpo-diff: shows information in a diff format colorful and paged.</p>
<p>dpo-make-patch: creates a patch file based on two versions of a podebconf file.</p>
<p>dpo-wrap: breaks the rows of a podebconf file in column 80.</p> <h2>DEPENDENCIES</h2>
<p>dpo-tools depends on other programs to work correctly. You must have the following major programs installed on your computer:</p>

<pre>        gettext utilities: msgfmt, msgcat, msgmerge
        awk
        colordiff
</pre><p>To install them on a Debian system or derivative:</p>
<pre>        $ sudo apt install gettext gawk colordiff
</pre><p>You will also want to use the podebconf-display-po program. To install it on a Debian system or derivative:</p>
<pre>        $ sudo apt install po-debconf
</pre> <h2>CONFIGURATION</h2>
<p>dpo-init-po.awk: adjust the NOME and EMAIL variables. If you use gawk, the variable ANO must be adjusted at the beginning of each year. You can uncomment the line that automatically detects the year, if your awk interpreter has support for the <b>strftime</b>() function.</p>
<p>dpo-init.po: edit the last line of the file to reflect the full path of the dpo-init.po.awk file, for instance: ~/bin/dpo-init-po.awk</p>
<p>dpo-make-patch: set the variable ID with the initials of your name.</p>
<p>dpo-apply-compendium: adjust the COMPENDIUM variable to reflect the full path of the compendium file, downloaded from http://i18n.debian.org/compendia/pt_BR/</p> <h2>EXAMPLES</h2>
<p>To initiate a new translation: the following commands sequence downloads a podebconf templates file, creates a podebconf file based on the downloaded templates file, initializes the podebconf file with frequently used information, updates the podebconf file with compendium strings, edits the podebconf file, breaks the lines of the podebconffile in column 80, checks if the podebconf file is well formed ands tests the display of the podebconf file:</p>

<pre>        $ dpo-get-templates package
        $ dpo-init-po package_version_templates.pot
        $ dpo-apply-compendium package_pt_BR.po
        $ vi package_pt_BR.po
        $ dpo-wrap package_pt_BR.po
        $ dpo-check package_pt_BR.po
        $ podebconf-display-po package_pt_BR.po
        send the package_pt_BR.po file to RFR
</pre><p>To review a translation made by another translator and generate a patch with change suggestions:</p>
<pre>        replace &quot;me&quot; with your initials in the following commands
        $ vi /etc/dpo-tools/make-patch
        $ cp package_pt_BR.po package_pt_BR.me.po
        $ vi package_pt_BR.me.po
        $ dpo-wrap package_pt_BR.me.po
        $ dpo-check package_pt_BR.me.po
        $ podebconf-display-po package_pt_BR.me.po
        $ dpo-make-patch package_pt_BR.po
        send the generated patch file, responding the RFR
</pre><p>To apply a new version of the templates file to a podebconf file previously translated:</p>
<pre>        $ dpo-get-templates package_pt_BR.po
        $ dpo-apply-templates package_pt_BR.po
</pre> <h2>CONTRIBUTING</h2>
<p>Contributions are welcome either by creating issues in git repository or in the form of merge requests. Please access:</p>
<p>https://salsa.debian.org/l10n-br-team/dpo-tools</p> <h2>LEIAME</h2>
<p>A LEIAME file is available in:</p>
<p>https://salsa.debian.org/l10n-br-team/dpo-tools-doc</p> <h2>AUTHORS</h2>
<p>dpo-tools was written by Adriano Rafael Gomes &lt;adrianorg@arg.eti.br&gt; and Paulo Henrique de Lima Santana &lt;phls@debian.org&gt;.</p>
<p>This manual page was written by Debian Brazilian Localization Team &lt;contato@debianbrasil.org.br&gt; for the Debian project (but may be used by others).</p>
