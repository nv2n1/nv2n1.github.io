---
title: "kitten-ask(1)"
name: "kitten-ask"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-ask/"
description: "kitten-ask – Ask the user for input"
---

<p>kitten-ask - Ask the user for input</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten ask </code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Ask the user for input</p> <h2>Options</h2>
<dl> 
<dt><b>--type, -t</b><i> [=line]</i></dt> 
<dd>Type of input. Defaults to asking for a line of text. <p>Choices: line, choices, file, password, yesno</p> </dd> 
<dt><b>--message, -m</b></dt> 
<dd>The message to display to the user. If not specified a default message is shown.</dd> 
<dt><b>--name, -n</b></dt> 
<dd>The name for this question. Used to store history of previous answers which can be used for completions and via the browse history readline bindings.</dd> 
<dt><b>--title, --window-title</b></dt> 
<dd>The title for the window in which the question is displayed. Only implemented for yesno and choices types.</dd> 
<dt><b>--choice, -c</b></dt> 
<dd>A choice for the choices type. Can be specified multiple times. Every choice has the syntax: ``letter[;color]:text``, where text is the choice text and letter is the selection key. letter is a single letter belonging to text. This letter is highlighted within the choice text. There can be an optional color specification after the letter to indicate what color it should be. For example: y:Yes and n;red:No</dd> 
<dt><b>--default, -d</b></dt> 
<dd>A default choice or text. If unspecified, it is y for the type yesno, the first choice for choices and empty for others types. The default choice is selected when the user presses the Enter key.</dd> 
<dt><b>--prompt, -p</b><i> [=&quot;&gt; &quot;]</i></dt> 
<dd>The prompt to use when inputting a line of text or a password.</dd> 
<dt><b>--unhide-key</b><i> [=u]</i></dt> 
<dd>The key to be pressed to unhide hidden text</dd> 
<dt><b>--hidden-text-placeholder</b></dt> 
<dd>The text in the message to be replaced by hidden text. The hidden text is read via STDIN.</dd> 
<dt><b>--help, -h</b><i> [=no]</i></dt> 
<dd>Show help for this command</dd>
</dl>
