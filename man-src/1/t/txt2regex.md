---

title: "txt2regex(1)"
name: "txt2regex"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txt2regex/"
description: "txt2regex – console regular expression wizard"
---

<p><b>txt2regex</b> -- console regular expression wizard</p> <h2>SYNOPSIS</h2>
<p>txt2regex [--nocolor|--whitebg] [--all|--prog programs]</p><p>txt2regex --showmeta</p><p>txt2regex --showinfo program [--nocolor]</p><p>txt2regex --history value [--all|--prog programs]</p><p>txt2regex --make label [--all|--prog programs]</p><h2>DESCRIPTION</h2>
<p><b>txt2regex</b> is a regular expression wizard that converts human sentences to regexes.</p>
<p>In a simple interactive console interface, the user answer questions and <b>txt2regex</b> builds the regexes for more than 20 programs.</p>
<p><i>https://aurelio.net/projects/txt2regex/</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Select all the available programs. Be aware that the list of available programs is long. You will need a terminal window with more than 40 lines for the user interface to fit. Also make sure that the <b>$LINES</b> shell variable is exported, so <b>txt2regex</b> can detect the current number of available lines.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the help message and quit.  </dd> 
<dt><b>--history &lt;value&gt;</b></dt> 
<dd>Print a regex from the given history data. The history value is shown in the last screen of the wizard, when you quit.  </dd> 
<dt><b>--make &lt;label&gt;</b></dt> 
<dd>Print a ready regex for the specified label. Inform an empty label to see the list of available labels.  </dd> 
<dt><b>--nocolor</b></dt> 
<dd>Do not use colors.  </dd> 
<dt><b>--prog &lt;program1,program2,...&gt;</b></dt> 
<dd>Specify which programs to use, separated by commas. Use <b>--showmeta</b> to see the complete list of available programs.  </dd> 
<dt><b>--showinfo &lt;program&gt;</b></dt> 
<dd>Print regex-related info about the specified program. Use <b>--nocolor</b> to have a text-only output (no control characters).  </dd> 
<dt><b>--showmeta</b></dt> 
<dd>Print a metacharacters table featuring all the programs.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version and quit.  </dd> 
<dt><b>--whitebg</b></dt> 
<dd>Adjust colors for white background terminals.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Using it as a wizard (interactive interface):</dt> 
<dd>   <pre>txt2regex</pre>    </dd> 
<dt>Specify a custom selection of programs for the wizard:</dt> 
<dd>   <pre>txt2regex --prog perl,python,php,javascript</pre>    </dd> 
<dt>Getting an extensive metacharacters table:</dt> 
<dd>   <pre>txt2regex --showmeta</pre>    </dd> 
<dt>Getting regex-related information about sed:</dt> 
<dd>   <pre>txt2regex --showinfo sed</pre>    </dd> 
<dt>Replay a regex by using history data:</dt> 
<dd>   <pre>txt2regex --history '16421¤:01¤:'</pre>    </dd> 
<dt>Getting handy ready-to-use regexes for common patterns:</dt> 
<dd>   <pre>txt2regex --make hour
txt2regex --make number3 --prog perl
txt2regex --make date2 --all</pre>    </dd>
</dl> <h2>WIZARD INTERFACE</h2>
<pre>+---------------------------------------+
| Top menu                              |
| Group menu                            |
|                                       |
| Regexes of the selected programs      |
| ...                                   |
| ...                                   |
|                                       |
| History                               |
| Prompt                                |
|                                       |
| The question                          |
| The answers                           |
| ...                                   |
| ...                                   |
+---------------------------------------+</pre>

 <h2>WIZARD COMMANDS</h2>
<table> <tr> <td style="text-align: center;"> <b>.</b></td> <td>Quit the program (with confirmation)</td> </tr> <tr> <td style="text-align: center;"> <b>0</b></td> <td>Reset the regular expression</td> </tr> <tr> <td style="text-align: center;"> <b>1-9</b></td> <td>Answers the questions</td> </tr> <tr> <td style="text-align: center;"> <b>*</b></td> <td>Toggles color ON/OFF</td> </tr> <tr> <td style="text-align: center;"> <b>/</b></td> <td>Add/remove programs</td> </tr> <tr> <td style="text-align: center;"> <b>|</b></td> <td>Insert an alternation (where allowed)</td> </tr> <tr> <td style="text-align: center;"> <b>(</b></td> <td>Open a new group (where allowed)</td> </tr> <tr> <td style="text-align: center;"> <b>)</b></td> <td>Close the opened group (if any)</td> </tr>
</table>
 <h2>BUGS</h2>
<p>https://github.com/aureliojargas/txt2regex/issues</p> <h2>AUTHOR</h2>
<p>Aurelio Jargas &lt;verde@aurelio.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2020 Aurelio Jargas, GNU GPL v2</p>
