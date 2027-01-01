---
title: "ispellaff2myspell(1)"
name: "ispellaff2myspell"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ispellaff2myspell/"
description: "ispellaff2myspell – A program to convert ispell affix tables to myspell format."
---

<p>ispellaff2myspell – A program to convert ispell affix tables to myspell format.</p> <h2>SYNOPSIS</h2>
<pre><code> ispellaff2myspell [options] &lt;affixfile&gt; --myheader your_header
   Options:
    --affixfile=s      Affix file
    --bylocale         Use current locale setup for upper/lowercase
                       conversion
    --charset=s        Use specified charset for upper/lowercase
                       conversion (defaults to latin1)
    --debug            Print debugging info
    --extraflags=s     Allow some non alphabetic flags
    --lowercase=s      Lowercase string
    --myheader=s       Header file
    --printcomments    Print commented lines in output
    --replacements=s   Replacements file
    --split=i          Split flags with more that i entries
    --uppercase=s      Uppercase string</code></pre><h2>DESCRIPTION</h2>
<p><b>ispellaff2myspell</b> is a script that will convert ispell affix tables to myspell format in a more or less successful way.</p>
<p>This script does not create the dict file. Something like</p>
<p>( echo `cat mydict.words+ | wc -l`; cat mydict.words+ ) &gt; mydict.dict</p>
<p>should do the work, with mydict.words+ being the munched wordlist</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--affixfile=s</b></dt> 
<dd>Affix file. You can put it directly in the command line.</dd> 
<dt><b>--bylocale</b></dt> 
<dd>Use current locale setup for upper/lowercase conversion. Make sure that the selected locale match the dictionary one, or you might get into trouble.</dd> 
<dt><b>--charset=s</b></dt> 
<dd>Use specified charset for upper/lowercase conversion (defaults to latin1). Currently allowed values for charset are: latin0, latin1, latin2, latin3.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print some debugging info.</dd> 
<dt><b>--extraflags:s</b></dt> 
<dd>Allows some non alphabetic flags. <p>When invoked with no value the supported flags are currently those corresponding to chars represented with the escape char <b>\</b> as first char. <b>\</b> will be stripped.</p> <p>When given with the flag prefix will allow that flag and strip the given prefix. Be careful when giving the prefix to properly escape chars, e.g. you will need <b>-e &quot;\\\\&quot;</b> or <b>-e '\\'</b> for flags like <b>\[</b> to be stripped to <b>[</b>. Otherwise you might even get errors. Use <b>-e &quot;^&quot;</b> to allow all flags and pass them unmodified.</p> <p>You will need a call to -e for each flag type, e.g., <b>-e &quot;\\\\&quot; -e &quot;~\\\\&quot;</b> (or <b>-e '\\' -e '~\\'</b>).</p> <p>When a prefix is explicitly set, the default value (anything starting by <b>\</b>) is disabled and you need to enable it explicitly as in previous example.</p> </dd> 
<dt><b>--lowercase=s</b></dt> 
<dd>Lowercase string. Manually set the string of lowercase chars. This requires <b>--uppercase</b> having exactly that string but uppercase.</dd> 
<dt><b>--myheader=s</b></dt> 
<dd>Header file. The myspell aff header. You need to write it manually. This can contain everything you want to be before the affix table</dd> 
<dt><b>--printcomments</b></dt> 
<dd>Print commented lines in output.</dd> 
<dt><b>--replacements=file</b></dt> 
<dd>Add a pre-defined replacements table taken from 'file' to the .aff file. Will skip lines not beginning with REP, and set the replacements number appropriately.</dd> 
<dt><b>--split=i</b></dt> 
<dd>Split flags with more that i entries. This can be of interest for flags having a lot of entries. Will split the flag in chunks containing <b>i</b> entries.</dd> 
<dt><b>--uppercase=s</b></dt> 
<dd>Uppercase string. Manually set the sring of uppercase chars. This requires <b>--lowercase</b> having exactly that string but lowercase.</dd>
</dl>
<p>If your encoding is currently unsupported you can send me a separate file with the two strings of lower and uppercase chars. Note that they must match exactly but case changed. It will look something like</p>

<pre>  $lowercase='a-zàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþ';
  $uppercase='A-ZÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞ';
</pre>
<p>A safer alternative against accidental recoding is to use octal codes for non 7bit chars. Above strings would then look like</p>

<pre>  $lowercase='a-z\340\341\342\343\344\345\346\347\350\351\352\353\354\355\356\357\360\361\362\363\364\365\366\370\371\372\373\374\375\376';
  $uppercase='A-Z\300\301\302\303\304\305\306\307\310\311\312\313\314\315\316\317\320\321\322\323\324\325\326\330\331\332\333\334\335\336';
</pre> <h2>SEE ALSO</h2>
<p>The OpenOffice.org Lingucomponent Project home page</p>
<p>&lt;http://lingucomponent.openoffice.org/index.html&gt;</p>
<p>and the document</p>
<p>&lt;http://lingucomponent.openoffice.org/affix.readme&gt;</p>
<p>that provides information about the basics of the myspell affix file format.</p>
<p>You can also take a look at</p>

<pre> /usr/share/doc/libmyspell-dev/affix.readme.gz
 /usr/share/doc/libmyspell-dev/README.compoundwords
 /usr/share/doc/libmyspell-dev/README.replacetable
</pre>
<p>in your Debian system.</p> <h2>AUTHORS</h2>
<p>Agustin Martin &lt;agustin.martin@hispalinux.es&gt;</p>
