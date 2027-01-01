---
title: "minput_get_command(3)"
name: "minput_get_command"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_get_command/"
description: "minput_get_command –"
---

<p>minput_get_command –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* minput_get_command (MSymbol language, MSymbol name, MSymbol command)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Get information about input method command(s).
The minput_get_command() function returns information about
the command @b command of the input method specified by @b language and
@b name.  An input method command is a pseudo key event to which one
or more actual input key sequences are assigned.
There are two kinds of commands, global and local.  A global
command has a global definition, and the description and the key
assignment may be inherited by a local command.  Each input method
defines a local command which has a local key assignment.  It may
also declare a local command that inherits the definition of a
global command of the same name.
If @b language is #Mt and @b name is #Mnil, this function returns
information about a global command.  Otherwise information about a
local command is returned.
If @b command is #Mnil, information about all commands is returned.
The return value is a @e well-formed plist (@ref m17nPlist) of this
format:
</pre>

<pre>  ((NAME DESCRIPTION STATUS [KEYSEQ ...]) ...)
</pre><p>NAME is a symbol representing the command name.</p>
<p>DESCRIPTION is an M-text describing the command, or <b>Mnil</b> if the command has no description.</p>
<p>STATUS is a symbol representing how the key assignment is decided. The value is <b>Mnil</b> (the default key assignment), <b>Mcustomized</b> (the key assignment is customized by per-user customization file), or <b>Mconfigured</b> (the key assignment is set by the call of <b>minput_config_command()</b>). For a local command only, it may also be <b>Minherited</b> (the key assignment is inherited from the corresponding global command).</p>
<p>KEYSEQ is a plist of one or more symbols representing a key sequence assigned to the command. If there's no KEYSEQ, the command is currently disabled (i.e. no key sequence can trigger actions of the command).</p>
<p>If <b>command</b> is not <b>Mnil</b>, the first element of the returned plist contains the information about <b>command</b>.</p> <h2>RETURN VALUE</h2>  <p>If the requested information was found, a pointer to a non-empty plist is returned. As the plist is kept in the library, the caller must not modify nor free it.</p>
<p>Otherwise (the specified input method or the specified command does not exist), NULL is returned. <br/>
</p> <h2>Example:</h2> 

<pre>MText *
get_im_command_description (MSymbol language, MSymbol name, MSymbol command)
{
  /* Return a description of the command COMMAND of the input method
     specified by LANGUAGE and NAME.  */
  MPlist *cmd = minput_get_command (language, name, command);
  MPlist *plist;
  if (! cmds)
    return NULL;
  plist = mplist_value (cmds);  /* (NAME DESCRIPTION STATUS KEY-SEQ ...) */
  plist = mplist_next (plist);  /* (DESCRIPTION STATUS KEY-SEQ ...) */
  return  (mplist_key (plist) == Mtext
       ? (MText *) mplist_value (plist)
       : NULL);
}
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
