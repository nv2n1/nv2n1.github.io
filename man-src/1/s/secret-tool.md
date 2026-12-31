---

title: "secret-tool(1)"
name: "secret-tool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-secret-tool/"
description: "secret-tool – Store and retrieve passwords"
---

<p>secret-tool – Store and retrieve passwords</p> <h2>SYNOPSIS</h2>
<p>secret-tool store --label='Label' {attribute} {value} ...</p><p>secret-tool lookup {attribute} {value} ...</p><p>secret-tool clear {attribute} {value} ...</p><p>secret-tool search [--all]{attribute} {value} ...</p><h2>DESCRIPTION</h2>
<p><b>secret-tool</b> is a command line tool that can be used to store and retrieve passwords.</p>
<p>Each password is stored in an item. Items are uniquely identified by a set of attribute keys and values. When storing a password you must specify unique pairs of attributes names and values, and when looking up a password you provide the same attribute name and value pairs.</p> <h2>STORE</h2>
<p>To store a password run <b>secret-tool</b> with the store argument. You must also specify a label for the password with the --label argument. This label will be displayed in the password manager.</p>
<p>Make sure to pass a unique set of attributes names and values when storing a password. If the attributes match an already existing item, it will be updated instead of creating a new item.</p>
<p>If invoked from a terminal or tty, then the password to store will be prompted for and only one line will be accepted.</p>
<p>A password to store can also be piped in via stdin. The password will be the contents of stdin until EOF. If you provide a newline via stdin it will be stored as part of the password.</p> <h2>LOOKUP</h2>
<p>To lookup a password run <b>secret-tool</b> with the lookup argument. Specify the same same attribute names and value pairs that you passed when storing the password.</p>
<p>If multiple items match the attribute provided, then the first password that is already unlocked will be returned. If necessary an item will be unlocked.</p>
<p>When printing the password to a terminal or tty, an extra newline will be added after the password.</p> <h2>CLEAR</h2>
<p>To remove a password run <b>secret-tool</b> with the clear argument. Specify the same attribute name and value pairs that you passed when storing the password.</p>
<p>All unlocked items that match the attributes will be removed.</p> <h2>SEARCH</h2>
<p>This command searches for and prints details on matching items in secret service. Specify the same attribute and value pairs that you passed in when storing the password. You can use the following options:</p>
<p><b>--all</b></p>
<p>Return all matching results, rather than just the one of the matches. Without this option, the first unlocked match returned from the service will be printed.</p>
<p><b>--unlock</b></p>
<p>Unlock items that are locked and then print out their details. Without this option, locked items are skipped.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Storing, retrieving, and clearing a password</b></p>
 <pre>$ secret-tool store --label='My password' key1 value1 key2 value2
Password: hunter2</pre>  <pre>$ secret-tool lookup key1 value1 key2 value2
hunter2</pre>  <pre>$ secret-tool clear key1 value1 key2 value2</pre> <h2>BUGS</h2>
<p>The bug tracker can be reached by visiting the website <b>https://gitlab.gnome.org/GNOME/libsecret/issues</b>. Before sending a bug report, please verify that you have the latest version of secret-tool. Many bugs (major and minor) are fixed at each release, and if yours is out of date, the problem may already have been solved.</p>
