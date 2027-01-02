---
title: "cdist-type__dot_file(7)"
name: "cdist-type__dot_file"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__dot_file/"
description: "cdist-type__dot_file – install file under user's home directory"
---

<p>cdist-type__dot_file – install file under user's home directory</p> <h2>DESCRIPTION</h2>
<p>This type installs a file (=<i>__object_id</i>) under user's home directory, providing a way to install per-user configuration files. File owner and group is deduced from user, for who file is installed.</p>
<p>Unlike regular __file type, you do not need make any assumptions, where user's home directory is.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>user</b></dt> 
<dd>User, for who file is installed</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>dirmode</b></dt> 
<dd>forwarded to <b>__directory</b> type as mode</dd> 
<dt><b>mode</b></dt> 
<dd>forwarded to <b>__file</b> type</dd> 
<dt><b>state</b></dt> 
<dd>forwarded to <b>__file</b> type</dd> 
<dt><b>source</b></dt> 
<dd>forwarded to <b>__file</b> type</dd> 
<dt><b>file</b></dt> 
<dd>forwarded to <b>__file</b> type This can be used if multiple users need to have a dotfile updated, which will result in duplicate object id errors. When using the file parameter the object id can be some unique value.</dd>
</dl><h2>MESSAGES</h2>
<p>This type inherits all messages from <b>file</b> type, and do not add any new.</p> <h2>EXAMPLES</h2> 
<pre># Install .forward file for user 'alice'. Since state is 'present',
# user is not meant to edit this file, all changes will be overridden.
# It is good idea to put warning about it in file itself.
__dot_file .forward --user alice --source &quot;$__files/forward&quot;
# Install .muttrc for user 'bob', if not already present. User can safely
# edit it, his changes will not be overwritten.
__dot_file .muttrc --user bob --source &quot;$__files/recommended_mutt_config&quot; --state exists
# Install default xmonad config for user 'eve'. Parent directory is created automatically.
__dot_file .xmonad/xmonad.hs --user eve --state exists --source &quot;$__files/xmonad.hs&quot;
# install .vimrc for root and some users
for user in root userx usery userz; do
    __dot_file &quot;${user}_dot_vimrc&quot; \
        --user $user \
        --file .vimrc \
        --state exists \
        --source &quot;$__files/$user/.vimrc&quot;
done
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__file</b>(7)</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Dmitry Bogatov. Free use of this software is granted under the terms of the GNU General Public License version 3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
