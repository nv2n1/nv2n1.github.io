---
title: "jose-fmt(1)"
name: "jose-fmt"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose-fmt/"
description: "jose-fmt – Converts JSON between serialization formats"
---

<p>jose-fmt – Converts JSON between serialization formats</p> <h2>SYNOPSIS</h2>
<pre><code>jose fmt [OPTIONS]</code></pre><h2>OVERVIEW</h2>
<p>This <b>jose fmt</b> command provides a mechanism for building and parsing JSON objects from the command line. It operates as a simple stack machine. All commands operate on the TOP item of the stack and, occasionally, the PREV item of the stack. Commands that require a specific type of value will indicate it in parentheses. For example: &quot;TOP (arr.)&quot;.</p>
<p>This program returns 0 on success or the index of the option which failed.</p> <h2>OPTIONS</h2>
<p>•<b>-0</b>, <b>--null</b> : Assert TOP to be null</p>

<p>•<b>-a</b>, <b>--append</b> : Append TOP to the end of PREV (arr.)</p>

<p>•<b>-a</b>, <b>--append</b> : Set missing values from TOP (obj.) into PREV (obj.)</p>

<p>•<b>-A</b>, <b>--array</b> : Assert TOP to be an array</p>

<p>•<b>-B</b>, <b>--boolean</b> : Assert TOP to be a boolean</p>

<p>•<b>-c</b>, <b>--copy</b> : Deep copy TOP, push onto TOP</p>

<p>•<b>-d</b> <i>NAME</i>, <b>--delete</b>=<i>NAME</i> : Delete NAME from TOP (obj.)</p>

<p>•<b>-d</b> , <b>--delete</b>= : Delete # from TOP (arr.)</p>

<p>•<b>-d</b> -, <b>--delete</b>=- : Delete # from the end of TOP (arr.)</p>

<p>•<b>-e</b>, <b>--empty</b> : Erase all items from TOP (arr./obj.)</p>

<p>•<b>-E</b>, <b>--equal</b> : Assert TOP to be equal to PREV</p>

<p>•<b>-f</b> <i>FILE</i>, <b>--foreach</b>=<i>FILE</i> : Write TOP (obj./arr.) to FILE, one line/item</p>

<p>•<b>-f</b> -, <b>--foreach</b>=- : Write TOP (obj./arr.) to STDOUT, one line/item</p>

<p>•<b>-F</b>, <b>--false</b> : Assert TOP to be false</p>

<p>•<b>-g</b> <i>NAME</i>, <b>--get</b>=<i>NAME</i> : Get item with NAME from TOP (obj.), push to TOP</p>

<p>•<b>-g</b> , <b>--get</b>= : Get # item from TOP (arr.), push to TOP</p>

<p>•<b>-g</b> -, <b>--get</b>=- : Get # item from the end of TOP (arr.), push to TOP</p>

<p>•<b>-i</b> , <b>--insert</b>= : Insert TOP into PREV (arr.) at #</p>

<p>•<b>-I</b>, <b>--integer</b> : Assert TOP to be an integer</p>

<p>•<b>-j</b> <i>JSON</i>, <b>--json</b>=<i>JSON</i> : Parse JSON constant, push onto TOP</p>

<p>•<b>-j</b> <i>FILE</i>, <b>--json</b>=<i>FILE</i> : Read from FILE, push onto TOP</p>

<p>•<b>-j</b> -, <b>--json</b>=- : Read from STDIN, push onto TOP</p>

<p>•<b>-l</b>, <b>--length</b> : Push length of TOP (arr./str./obj.) to TOP</p>

<p>•<b>-M</b> , <b>--move</b>= : Move TOP back # places on the stack</p>

<p>•<b>-N</b>, <b>--number</b> : Assert TOP to be a number</p>

<p>•<b>-o</b> <i>FILE</i>, <b>--output</b>=<i>FILE</i> : Write TOP to FILE</p>

<p>•<b>-o</b> -, <b>--output</b>=- : Write TOP to STDOUT</p>

<p>•<b>-O</b>, <b>--object</b> : Assert TOP to be an object</p>

<p>•<b>-q</b> <i>STR</i>, <b>--quote</b>=<i>STR</i> : Convert STR to a string, push onto TOP</p>

<p>•<b>-Q</b>, <b>--query</b> : Query the stack by deep copying and pushing onto TOP</p>

<p>•<b>-R</b>, <b>--real</b> : Assert TOP to be a real</p>

<p>•<b>-s</b> <i>NAME</i>, <b>--set</b>=<i>NAME</i> : Sets TOP into PREV (obj.) with NAME</p>

<p>•<b>-s</b> , <b>--set</b>= : Sets TOP into PREV (obj.) at #</p>

<p>•<b>-s</b> -, <b>--set</b>=- : Sets TOP into PREV (obj.) at # from the end</p>

<p>•<b>-S</b>, <b>--string</b> : Assert TOP to be a string</p>

<p>•<b>-t</b> , <b>--truncate</b>= : Shrink TOP (arr.) to length #</p>

<p>•<b>-t</b> -, <b>--truncate</b>=- : Discard last # items from TOP (arr.)</p>

<p>•<b>-T</b>, <b>--true</b> : Assert TOP to be true</p>

<p>•<b>-u</b> <i>FILE</i>, <b>--unquote</b>=<i>FILE</i> : Write TOP (str.) to FILE without quotes</p>

<p>•<b>-u</b> -, <b>--unquote</b>=- : Write TOP (str.) to STDOUT without quotes</p>

<p>•<b>-U</b>, <b>--unwind</b> : Discard TOP from the stack</p>

<p>•<b>-x</b>, <b>--extend</b> : Append items from TOP to the end of PREV (arr.)</p>

<p>•<b>-x</b>, <b>--extend</b> : Set all values from TOP (obj.) into PREV (obj.)</p>

<p>•<b>-X</b>, <b>--not</b> : Invert the following assertion</p>

<p>•<b>-y</b>, <b>--b64load</b> : URL-safe Base64 decode TOP (str.), push onto TOP</p>

<p>•<b>-Y</b>, <b>--b64dump</b> : URL-safe Base64 encode TOP, push onto TOP</p> <h2>EXAMPLES</h2>
<p>Extract the <b>alg</b> parameter from a JWE Protected Header:</p>
 <pre>$ jose fmt -j &quot;$jwe&quot; -Og protected -yOg alg -Su-
A128KW</pre> <p>List all JWKs in a JWKSet (one per line):</p>
 <pre>$ echo &quot;$jwkset&quot; | jose fmt -j- -Og keys -Af-
{&quot;kty&quot;:&quot;oct&quot;,...}
{&quot;kty&quot;:&quot;EC&quot;,...}</pre> <p>Change the algorithm in a JWK:</p>
 <pre>$ echo &quot;$jwk&quot; | jose fmt -j- -j '&quot;A128GCM&quot;' -s alg -Uo-
{&quot;kty&quot;:&quot;oct&quot;,&quot;alg&quot;:&quot;A128GCM&quot;,...}</pre> <p>Build a JWE template:</p>
 <pre>$ jose fmt -j '{}' -cs unprotected -q A128KW -s alg -UUo-
{&quot;unprotected&quot;:{&quot;alg&quot;:&quot;A128KW&quot;}}</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p>
