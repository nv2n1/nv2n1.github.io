---
title: "quiz(6)"
name: "quiz"
section: "6"
letter: "q"
url: "/docs/linux/man/6-quiz/"
description: "quiz – random knowledge tests"
---

<p><code>quiz</code> – random knowledge tests</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>quiz</code></td> <td>[<code>-t</code>] [<code>-i</code> <var>file</var>] [<var>question answer</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>quiz</code> utility tests your knowledge of random facts. It has a database of subjects from which you can choose. With no arguments, <code>quiz</code> displays the list of available subjects.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-t</code></dt> 
<dd>Use tutorial mode, in which questions are repeated later if you didn't get them right the first time, and new questions are presented less frequently to help you learn the older ones.</dd> 
<dt><code>-i</code></dt> 
<dd>Specify an alternative index file.</dd>
</dl>
<p>Subjects are divided into categories. You can pick any two categories from the same subject. <code>quiz</code> will ask questions from the first category and it expects answers from the second category. For example, the command “quiz victim killer” asks questions which are the names of victims, and expects you to answer with the cause of their untimely demise, whereas the command “quiz killer victim” works the other way around.</p>
<p>If you get the answer wrong, <code>quiz</code> lets you try again. To see the right answer, enter a blank line.</p> <h3>Index and Data File Syntax</h3>
<p>The index and data files have a similar syntax. Lines in them consist of several categories separated by colons. The categories are regular expressions formed using the following meta-characters:</p>
 <dl> 
<dt>pat|pat</dt> 
<dd>alternative patterns</dd> 
<dt>{pat}</dt> 
<dd>optional pattern</dd> 
<dt>[pat]</dt> 
<dd>delimiters, as in pat[pat|pat]pat</dd>
</dl> <p>In an index file, each line represents a subject. The first category in each subject is the pathname of the data file for the subject. The remaining categories are regular expressions for the titles of each category in the subject.</p>
<p>In data files, each line represents a question/answer set. Each category is the information for the question/answer for that category.</p>
<p>The backslash character (``\'') is used to quote syntactically significant characters, or at the end of a line to signify that a continuation line follows.</p>
<p>If either a question or its answer is empty, <code>quiz</code> will refrain from asking it.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/games/bsdgames/quiz</dt> 
<dd>The default index and data files.</dd>
</dl> <h2>BUGS</h2>
<p><code>quiz</code> is pretty cynical about certain subjects.</p>
