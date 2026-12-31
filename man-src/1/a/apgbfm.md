---

title: "apgbfm(1)"
name: "apgbfm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apgbfm/"
description: "apgbfm – APG Bloom filter management program"
---

<p>apgbfm – APG Bloom filter management program</p>
 <h2>SYNOPSIS</h2>
<pre><code>apgbfm -f filter -n numofwords [-q] [-s]
apgbfm -f filter -d dictfile [-q] [-s]
apgbfm -f filter -a word [-q]
apgbfm -f filter -A dictfile [-q]
apgbfm -f filter -c word [-q]
apgbfm -f filter -C dictfile [-q]
apgbfm -i filter
apgbfm [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>apgbfm</b> is used to manage Bloom filter that is used to restrict password generation in <b>APG</b> password generation software. Usage of the Bloom filter allows one to speed up password check for large dictionaries and has some other benefits.</p>
<p>The idea to use Bloom filter for that purpose is came from the description of the <b>OPUS</b> project <b>OPUS: Preventing Weak Password Choices</b> <i>Purdue Technical Report CSD-TR 92-028</i> written by <i>Eugene H. Spafford</i>.</p>
<p>You can obtain this article from: <br/> <i>http://www.cerias.purdue.edu/homes/spaf/tech-reps/9128.ps</i> <br/> It has very nice description of Bloom filter and it's advantages for password checking systems.</p>
<p>In simple words, <b>apgbfm</b> generates <i>n</i> hash values for every word and sets corresponding bits in filter file to 1. To check the word <b>apgbfm</b> generates the same hash functions for that word and if all <i>n</i> corresponding bits in filter file are set to 1 then it suppose that word exists in dicionary. <b>apgbfm</b> uses <b>SHA-1</b> as a hash function.</p>
<p><b>apgbfm</b> can be used as standalone utility, not only with <b>apg</b>, or <b>apgd</b>.</p>
<dl> 
<dt><b>WARNING !!!</b></dt> 
<dd>Filter file format can be changed in the future. I'll try to make file formats compatible but i can not guaranty this.</dd> 
<dt><b>WARNING !!!</b></dt> 
<dd><b>apgbfm</b> may slow down your computer during filter creation.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f <i>filter</i></b></dt> 
<dd>use <i>filter</i> as the name for Bloom filter filename.</dd> 
<dt><b>-i <i>filter</i></b></dt> 
<dd>print information about <i>filter</i>.</dd> 
<dt><b>-n numofwords</b></dt> 
<dd>create new empty filter for <b>numofwords</b> number of words. Useful when you want to fill filter dynamicaly.</dd> 
<dt><b>-d <i>dictfile</i></b></dt> 
<dd>create new filter from <i>dictfile</i>. It may take a lot of time to generate filter from a big dictionary. In that dictionary you may place words (one per line) that should not appear as generated passwords. For example: user names common words, etc. You even can use one of the dictionaries that come with <i>dictionary password crackers</i>. This check is case sensitive. For example, if you want to reject word 'root', you should insert in <i>dictfile</i> words: root, Root, RoOt, ... , ROOT. To indicate that program is working <b>apgbfm</b> prints dot for every 100 words added in dictionary.</dd> 
<dt><b>-a word</b></dt> 
<dd>add <b>word</b> to the filter.</dd> 
<dt><b>-A <i>dictfile</i></b></dt> 
<dd>add all words from <i>dictfile</i> to the filter. To indicate that program is working <b>apgbfm</b> prints dot for every 100 words added in dictionary.</dd> 
<dt><b>-c word</b></dt> 
<dd>check <b>word</b> for appearance in the filter.</dd> 
<dt><b>-C <i>dictfile</i></b></dt> 
<dd>check every word from <i>dictfile</i> for appearance in the filter.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode.</dd> 
<dt><b>-s</b></dt> 
<dd>create new filter in case-insensitive mode.</dd> 
<dt><b>-v</b></dt> 
<dd>print version information.</dd> 
<dt><b>-h</b></dt> 
<dd>print help information.</dd>
</dl> <h2>EXIT CODE</h2>
<p>On successful completion of its task, <b>apgbfm</b> will complete with exit code 0. An exit code of -1 indicates an error occurred. Textual errors are written to the standard error stream.</p> <h2>FILES</h2>
<p><b>None.</b></p> <h2>BUGS</h2>
<p><b>None.</b> If you've found one, please send bug description to the author.</p>
<p>This man page is Alpha too.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-apg/">apg</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Adel I. Mirzazhanov, &lt;a-del@iname.com&gt; <br/> Project home page: http://www.adel.nursat.kz/apg/</p>
