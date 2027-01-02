---
title: "grcat(1)"
name: "grcat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcat/"
description: "grcat – read from standard input, colourise it and write to standard output"
---

<p>grcat – read from standard input, colourise it and write to standard output</p> <h2>SYNOPSIS</h2>
<pre><code>grcat configuration</code></pre><h2>DESCRIPTION</h2>
<p><i>configuration</i> is a name of a configuration file. Directories ~/.grc/, /usr/local/share/grc/, /usr/share/grc/ are searched for the file (in this order).</p>
<p>If the file is not found, it is assumed to be an absolute path of a configuration file located elsewhere.</p>
<p>Configuration file consists of entries, one per regexp, entries are separated with lines with first character non-alphanumeric (except #). Lines beginning with # or empty lines are ignored.</p>
<p>Each entry consists of several lines. Each line has form: <i>keyword=value</i> where keyword is one of: <b>regexp</b>, <b>colours</b>, <b>command</b>, <b>concat</b>, <b>skip</b>, <b>count</b>. Only <b>regexp</b> is mandatory, but it does not have much sense by itself unless you specify at least a <b>colour</b> or <b>command</b> keyword as well.</p>
<p><i>regexp</i> is the regular expression to match</p>
<p><i>colours</i> is the list of colours, separated by commas (you can specify only one colour), each colour per one regexp group specified in regexp.</p>
<p><i>command</i> is command to be executed when regexp matches. Its output will be mixed with normal stdout, use redirectors ( &gt;/dev/null) if you want to supress it.</p>
<p><i>replace</i> means the regular expression match will be replaced by the value, all the preceeding regular expressions will be evaluated against the original text, all the following regular expressions will be evaluated against the replaced text</p>
<p><i>skip</i> can be either <b>yes</b>, or <b>no</b>, if yes, the matched line will be skipped and not displayed in output. Default is no.</p>
<p><i>count</i> is one of words: <b>once</b>, <b>more</b>, or <b>stop</b>.</p>
<p><b>once</b> means that if the regexp is matched, its first occurrence is coloured and the program will continue with other regexp's.</p>
<p><b>more</b> means that if there are multiple matches of the regexp in one line, all of them will be coloured.</p>
<p><b>stop</b> means that the regexp will be coloured and program will move to the next line (i.e. ignoring other regexp's)</p>
<p>Regular expressions are evaluated from top to bottom, this allows nested and overlapped expressions. (e.g. you colour everything inside parentheses with one colour, and if a following expression matches the text inside parentheses, it will be also coloured)</p>
 <h2>OPTIONS</h2>
<p>None so far.</p> <h2>SEE ALSO</h2>
<p><b>grc</b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Radovan Garabík &lt;garabik @ kassiopeia.juls.savba.sk&gt;</p>
