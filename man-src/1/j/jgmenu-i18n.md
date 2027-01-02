---
title: "jgmenu-i18n(1)"
name: "jgmenu-i18n"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu-i18n/"
description: "jgmenu-i18n – support translation of jgmenu flavoured CSV menu data"
---

<p>jgmenu-i18n – support translation of jgmenu flavoured CSV menu data</p> <h2>SYNOPSIS</h2>
<p>jgmenu_run i18n &lt;translation-file&gt;</p><p>jgmenu_run i18n --init [&lt;translation-file&gt;]</p><h2>DESCRIPTION</h2>
<p>jgmenu_run i18n<i> reads jgmenu flavoured CSV menu data from</i> <i>stdin and either translates it, or creates a po style translation file</i></p>
<p>The &lt;<i>translation-file</i>&gt; argument can be a file or directory. If it is the latter, translation files will be searched for in this directory based on the environment variable $LANG, which will be assumed to be in the format ll_CC.UTF8<i> where ll</i> is an ISO 639 two-letter language code and CC<i> is an ISO 3166 two-letter</i> <i>country code.</i> <i>Files named ll_CC</i> and ll<i> will be used in said order.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--init<i></i></b></dt> 
<dd>Create a template po style translation file with blank msgid entries</dd>
</dl>
 <h2>EXAMPLES</h2> <h3>Create translation file template for manual translation</h3>
<p>Modules jgmenu-apps(1) and jgmenu-ob(1) have built-in i18n support. In order to use this features, a translation file is required. Here follow examples of how a translation file can be created:</p>
<p>Example 1.</p>
<dl> 
 
<dd> <pre>jgmenu_run ob | jgmenu_run i18n --init &gt;sv
<i></i></pre> </dd>
</dl>
<p>Example 2.</p>
<dl> 
 
<dd> <pre>jgmenu_run i18n --init &lt;prepend.csv &gt;sv
<i></i></pre> </dd>
</dl>
<p>The result of the above commands would be a skeleton translation file (sv<i> in this case) containing entries like this:</i></p>
<dl> 
 
<dd> <pre>msgid &quot;Web Browser&quot;
msgstr &quot;&quot;
<i></i></pre> </dd>
</dl>
<p>Manually translate the empty msgstr fields.</p> <h3>Use translation file</h3>
<p>If using modules jgmenu-apps(1) or jgmenu-ob(1), just set csv_i18n<i> in jgmenurc to directly point to a translation-file</i> <i>or a directory containing translation files.</i></p>
<p>In special circumstances, you may wish to include i18n in command plumbing. Here follow an example of how this could be constructed:</p>
<dl> 
 
<dd> <pre>&lt;csv-generating-command&gt; \
    | jgmenu_run i18n &lt;translation-file&gt; \
    | jgmenu --vsimple
<i></i></pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Johan Malm.</p>
