---
title: "nala-history(8)"
name: "nala-history"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-history/"
description: "nala-history – subcommand for interacting with nala's history"
---

<p>nala-history – subcommand for interacting with nala's history</p> <h2>SYNOPSIS</h2>
<p>nala history [--options]</p><p>nala history COMMAND [--options]</p><h2>DESCRIPTION</h2>
<p><b>nala history</b> with no subcommands will show a summary of all transactions made.</p>
<p><b>nala history info</b> [<i>ID</i>] shows information about a specific transaction</p> <p><i>last</i> can be used as the <i>ID</i> to get the last transaction</p> <p><b>nala history redo</b> [<i>ID</i>] redo the specified transaction</p> <p><i>last</i> can be used as the <i>ID</i> to redo the last transaction</p>
<p>This subcommand accepts the same switches as <b>install</b> or <b>remove</b></p> <p><b>nala history undo</b> [<i>ID</i>] undo the specified transaction</p> <p><i>last</i> can be used as the <i>ID</i> to undo the last transaction</p>
<p>This subcommand accepts the same switches as <b>install</b> or <b>remove</b></p> <h2>OPTIONS</h2>
<dl> 
<dt>--installed</dt> 
<dd>Show only packages that were explicitly installed with Nala.</dd>
</dl> <p>For example, If you were to install <i>libreoffice</i> this switch will only show that package and not its dependencies.</p> <dl> 
<dt>--debug</dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt>-v, --verbose</dt> 
<dd>Disable scrolling text and print extra information</dd> 
<dt>-h, --help</dt> 
<dd>Shows this man page.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
