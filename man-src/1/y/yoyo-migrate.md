---
title: "yoyo-migrate(1)"
name: "yoyo-migrate"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yoyo-migrate/"
description: "usage: – Database schema migration tool"
---

<p>usage: – Database schema migration tool</p> <h2>DESCRIPTION</h2>
<p>usage: yoyo [-h] [--config CONFIG] [-v] [-b] [--no-config-file]</p>
<dl> 
 
<dd>{init,apply,develop,list,rollback,reapply,mark,unmark,break-lock,new} ...</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>{init,apply,develop,list,rollback,reapply,mark,unmark,break-lock,new}</dt> 
<dd>Commands help</dd> 
<dt>init</dt> 
<dd>Initialize a new project</dd> 
<dt>apply</dt> 
<dd>Apply migrations</dd> 
<dt>develop</dt> 
<dd>Apply migrations without prompting. If there are no unapplied migrations, reapply the last migration</dd> 
<dt>list</dt> 
<dd>List all available and applied migrations. Each listed migration is prefixed with either A (applied) or U (unapplied)</dd> 
<dt>rollback</dt> 
<dd>Rollback migrations</dd> 
<dt>reapply</dt> 
<dd>Rollback then reapply migrations</dd> 
<dt>mark</dt> 
<dd>Mark migrations as applied, without running them</dd> 
<dt>unmark</dt> 
<dd>Unmark applied migrations, without rolling them back</dd> 
<dt>break-lock</dt> 
<dd>Break migration locks</dd> 
<dt>new</dt> 
<dd>Create a new migration</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--config</b>, <b>-c</b> CONFIG</dt> 
<dd>Path to config file</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output. Use multiple times to increase level of verbosity</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>Run in batch mode. Turns off all user prompts</dd> 
<dt><b>--no-config-file</b>, <b>--no-cache</b></dt> 
<dd>Don't look for a yoyo.ini config file</dd>
<dd>{init,apply,develop,list,rollback,reapply,mark,unmark,break-lock,new} ...</dd></dl> <h3>positional arguments:</h3>
<dl> 
<dt>{init,apply,develop,list,rollback,reapply,mark,unmark,break-lock,new}</dt> 
<dd>Commands help</dd> 
<dt>init</dt> 
<dd>Initialize a new project</dd> 
<dt>apply</dt> 
<dd>Apply migrations</dd> 
<dt>develop</dt> 
<dd>Apply migrations without prompting. If there are no unapplied migrations, reapply the last migration</dd> 
<dt>list</dt> 
<dd>List all available and applied migrations. Each listed migration is prefixed with either A (applied) or U (unapplied)</dd> 
<dt>rollback</dt> 
<dd>Rollback migrations</dd> 
<dt>reapply</dt> 
<dd>Rollback then reapply migrations</dd> 
<dt>mark</dt> 
<dd>Mark migrations as applied, without running them</dd> 
<dt>unmark</dt> 
<dd>Unmark applied migrations, without rolling them back</dd> 
<dt>break-lock</dt> 
<dd>Break migration locks</dd> 
<dt>new</dt> 
<dd>Create a new migration</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--config</b>, <b>-c</b> CONFIG</dt> 
<dd>Path to config file</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output. Use multiple times to increase level of verbosity</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>Run in batch mode. Turns off all user prompts</dd> 
<dt><b>--no-config-file</b>, <b>--no-cache</b></dt> 
<dd>Don't look for a yoyo.ini config file</dd>
</dl>
