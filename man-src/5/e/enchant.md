---
title: "enchant(5)"
name: "enchant"
section: "5"
letter: "e"
url: "/docs/linux/man/5-enchant/"
description: "Enchant – enchant language tags, ordering files and personal word lists"
---

<p>Enchant – enchant language tags, ordering files and personal word lists</p> <h2>LANGUAGE TAGS</h2>
<p>Enchant identifies dictionaries by their language tag. A language tag is typically an IETF BCP 47 language tag of the form <i>LANGUAGE_COUNTRY</i>; for example, <i>en_US</i> or <i>zh_SG</i>. Multiple dictionaries may be used together by giving a comma-separated list; for example <i>en_GB,fr_FR</i>. This can be useful for checking multi-lingual text, or for using specialised word lists for a particular subject, project or document (these might have names such as <i>en-medical</i> or <i>en-my-novel</i>).</p> <h2>ORDERING FILE</h2>
<p>Enchant uses global and per-user ordering files named <i>enchant.ordering</i> to decide which spelling provider to use for particular languages. The per-user file takes precedence.</p>
<p>The ordering file takes the form <i>language_tag:&lt;comma-separated list of spelling</i> <i>providers&gt;</i>. To see what dictionaries are available, run <i>enchant-lsmod-2</i>. ‘*’ is used to mean “use this ordering for all languages, unless instructed otherwise.” For example:</p>
<dl> 
 
<dd>*:aspell,hunspell,nuspell <br/> en:aspell,hunspell,nuspell <br/> en_GB:hunspell,nuspell,aspell <br/> fr:hunspell,nuspell,aspell</dd>
</dl> <h2>PERSONAL WORD LISTS</h2>
<p>Personal word lists are simple plain text files with one word per line. The name of the file starts with the language tag and ends <i>.dic</i>. Each personal word list has a corresponding exclude file, ending in <i>.exc</i>, which lists words that are found in the dictionary but that the user wants to be considered invalid. The files are stored in an Enchant configuration directory; see <b>FILES AND DIRECTORIES</b> below. Lines starting with a hash sign ‘#’ are ignored.</p> <h3>SHARING PERSONAL WORD LISTS BETWEEN SPELL-CHECKERS</h3>
<p>It is possible, and usually safe, to share Enchant’s personal word lists with other spelling checkers that use the same format (note that other spell-checkers may not support comments!). The spell-checkers known to be compatible are Hunspell, Nuspell and Ispell. (Although Enchant does not support Ispell as a provider, it’s still fine to share word lists with it.) Other spell-checkers supported by Enchant are either incompatible, or have no personal word list mechanism. There may well be yet other spell-checkers, unknown to Enchant, that use the same format.</p>
<p>Some applications use Hunspell or Nuspell, but store the personal word list under another name or in another location; Firefox and Thunderbird do this. Firefox also seems to reorder its word list when updating it; again, this is OK, as the result is still in the same format.</p>
<p>To share word lists with Enchant, find the other spelling checker’s word list file, e.g. <i>~/.hunspell_fr_FR</i> or <i>~/.config/nuspell/fr_FR</i>, and merge it with the corresponding Enchant file, in this case <i>~/.config/enchant/fr_FR.dic</i>. Use the following command, replacing <i>ENCHANT-DICT</i> and <i>OTHER-DICT</i> with the corresponding dictionary file names:</p>
<dl> 
 
<dd>cat ENCHANT-DICT OTHER-DICT | sort -u &gt; merged.txt</dd>
</dl>
<p>Take a look at <i>merged.txt</i> to check the merge has worked, then</p>
<dl> 
 
<dd>mv merged.txt ENCHANT-DICT <br/> rm OTHER-DICT <br/> ln -s OTHER-DICT ENCHANT-DICT</dd>
</dl>
<p>to replace the other dictionary file with a link to the Enchant dictionary, again filling in the name of the dictionary files.</p> <h2>ENVIRONMENT</h2>
<p>The following variables affect the behavior of Enchant:</p>
<dl> 
<dt><i>ENCHANT_CONFIG_DIR</i></dt> 
<dd>A directory in which Enchant should look for configuration files. See below.</dd> 
<dt><i>G_MESSAGES_DEBUG</i></dt> 
<dd>Enchant uses GLib's log functions, with the domain <i>libenchant</i>, to output messages useful for debugging. Setting <i>G_MESSAGES_DEBUG</i> to <i>libenchant</i> will cause Enchant to output debugging messages to standard error. See the GLib documentation for more details.</dd>
</dl> <h2>FILES AND DIRECTORIES</h2>
<p>Enchant looks in the following places for user files, in decreasing order of precedence:</p>
<dl> 
<dt><i>ENCHANT_CONFIG_DIR</i></dt> 
<dd>(If the environment variable is set.)</dd> 
<dt><i>XDG_CONFIG_HOME/enchant</i> (non-Windows systems)</dt> 
<dd>Default: <i>~/.config/enchant</i></dd> 
<dt><i>CSIDL_LOCAL_APPDATA\enchant</i> (Windows systems)</dt> 
<dd>Default: <i>C:\Documents and Settings\</i>username<i>\Local Settings\Application Data\enchant</i></dd>
</dl>
<p>Dictionaries for some providers are looked for in a subdirectory with the same name as the provider, for example <i>~/.config/enchant/hunspell</i>. Currently this works for Hspell, Hunspell, Nuspell and Voikko.</p>
<p>Providers also look in specific system directories, and in some cases and user directories, for their dictionaries; see the documentation for each provider.</p>
<p>In addition, Enchant looks in the following systems directories for ordering files:</p>
<dl> 
<dt><i>/etc/enchant-2</i></dt> 
<dd>(Or the equivalent location relative to the enchant library for a relocatable build.)</dd> 
<dt><i>/usr/share/enchant-2</i></dt> 
<dd>(Or the equivalent location relative to the enchant library for a relocatable build.)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-enchant-2/">enchant-2</a></b>(1), <b><a href="/docs/linux/man/1-enchant-lsmod-2/">enchant-lsmod-2</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Dom Lachowicz and Reuben Thomas.</p>
