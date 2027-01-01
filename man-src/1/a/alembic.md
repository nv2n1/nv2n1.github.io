---

title: "alembic(1)"
name: "alembic"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alembic/"
description: "alembic – lightweight database migration tool for usage with the SQLAlchemy"
---

<p>alembic – lightweight database migration tool for usage with the SQLAlchemy</p> <h2>DESCRIPTION</h2>
<p>usage: alembic [-h] [-c CONFIG] [-n NAME] [-x X] [--raiseerr]</p>
<dl> 
 
<dd>{branches, current, downgrade, edit, heads, history, init, list_templates, merge, revision, show, stamp, upgrade} ...</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
 
<dd>{branches, current, downgrade, edit, heads, history, init, list_templates, merge, revision, show, stamp, upgrade}</dd>
</dl>
<dl> 
<dt>branches</dt> 
<dd>Show current branch points</dd> 
<dt>current</dt> 
<dd>Display the current revision for a database.</dd> 
<dt>downgrade</dt> 
<dd>Revert to a previous version.</dd> 
<dt>edit</dt> 
<dd>Edit revision script(s) using $EDITOR</dd> 
<dt>heads</dt> 
<dd>Show current available heads in the script directory</dd> 
<dt>history</dt> 
<dd>List changeset scripts in chronological order.</dd> 
<dt>init</dt> 
<dd>Initialize a new scripts directory.</dd> 
<dt>list_templates</dt> 
<dd>List available templates</dd> 
<dt>merge</dt> 
<dd>Merge two revisions together. Creates a new migration file. .. versionadded:: 0.7.0 .. seealso:: :ref:`branches`</dd> 
<dt>revision</dt> 
<dd>Create a new revision file.</dd> 
<dt>show</dt> 
<dd>Show the revision(s) denoted by the given symbol.</dd> 
<dt>stamp</dt> 
<dd>'stamp' the revision table with the given revision; don't run any migrations.</dd> 
<dt>upgrade</dt> 
<dd>Upgrade to a later version.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> CONFIG, <b>--config</b> CONFIG</dt> 
<dd>Alternate config file</dd> 
<dt><b>-n</b> NAME, <b>--name</b> NAME</dt> 
<dd>Name of section in .ini file to use for Alembic config</dd> 
<dt><b>-x</b> X</dt> 
<dd>Additional arguments consumed by custom env.py scripts, e.g. <b>-x</b> setting1=somesetting <b>-x</b> setting2=somesetting</dd> 
<dt><b>--raiseerr</b></dt> 
<dd>Raise a full stack trace on error</dd>
</dl>
