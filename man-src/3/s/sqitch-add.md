---
title: "sqitch-add(3)"
name: "sqitch-add"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-add/"
description: "sqitch-add – Add a database change to plans"
---

<p>sqitch-add - Add a database change to plans</p> <h2>Synopsis</h2>
<pre><code>  sqitch add widgets [options
  sqitch add blankets --all
  sqitch add --change sprockets pg sql
  sqitch add slinkies --require sprockets --set schema=industry</code></pre><h2>Description</h2>
<p>This command adds a database change to one or more plans. This will result in the creation of script files in the deploy, revert, and verify directories, and possibly others. The content of these files is determined by the evaluation of templates. By default, system templates in <i>$(prefix)/etc/sqitch/templates</i> are used. These can be overridden by a single user by creating templates in <i>~/.sqitch/templates/</i> See &quot;Templates&quot; for details.</p>
<p>The paths and extensions of the generated scripts depend on the configuration of Sqitch targets, engines, and the core. See sqitch-configuration for details.</p>
<p>Note that the name of the new change must adhere to the rules as defined in sqitchchanges.</p>
<p>By default, the &quot;add&quot; command will add the change to the default plan and the scripts to any top directories for that plan, as defined by the core configuration and command-line options. This works well for projects in which there is a single plan with separate top directories for each engine, for example. Pass the &quot;--all&quot; option to have it iterate over all known plans and top directories (as specified for engines and targets) and add the change to them all.</p>
<p>To specify which plans and top directories to which the change and its scripts will be added, pass the target, engine, or plan file names as arguments. Use &quot;--change&quot; to disambiguate the tag and change names from the other parameters if necessary (or preferable). See &quot;Examples&quot; for examples.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-c&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
 
<dt>&quot;--change-name&quot;</dt> 
<dd>The name of the change to add. The name can be specified with or without this option, but the option can be useful for disambiguating the change name from other arguments.</dd> 
<dt>&quot;-r&quot;</dt> 
 
<dt>&quot;--requires&quot;</dt> 
<dd>Name of a change that is required by the new change. May be specified multiple times. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-x&quot;</dt> 
 
<dt>&quot;--conflicts&quot;</dt> 
<dd>Name of a change that conflicts with the new change. May be specified multiple times. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-a&quot;</dt> 
 
<dt>&quot;--all&quot;</dt> 
<dd>Add the change to all plans in the project. Cannot be mixed with target, engine, or plan file name arguments; doing so will result in an error. Useful for multi-plan projects in which changes should be kept in sync. Overrides the value of the &quot;add.all&quot; configuration; use &quot;--no-all&quot; to override a true &quot;add.all&quot; configuration.</dd> 
<dt>&quot;-n&quot;</dt> 
 
<dt>&quot;--note&quot;</dt> 
<dd>A brief note describing the purpose of the change. The note will be attached to the change as a comment. Multiple invocations will be concatenated together as separate paragraphs. <p>For you Git folks out there, &quot;-m&quot; also works.</p> </dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use in the templates. The format must be &quot;name=value&quot;, e.g., &quot;--set comment='This one is for you, babe.'&quot;.</dd> 
<dt>&quot;--template-directory&quot;</dt> 
<dd>Location to look for the templates. If none is specified, &quot;add&quot; will first look in <i>~/.sqitch/templates/</i> for each template, and fall back on <i>$(prefix)/etc/sqitch/templates</i>.</dd> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--template&quot;</dt> 
 
<dt>&quot;--template-name&quot;</dt> 
<dd>Name of the templates to use for the scripts. When Sqitch searches the template directory for templates, it uses this name to find them in subdirectories named for the various types of scripts, including:</dd>
</dl> <dl> 
<dt>&quot;deploy/$name.tmpl&quot;</dt> 
 
<dt>&quot;revert/$name.tmpl&quot;</dt> 
 
<dt>&quot;verify/$name.tmpl&quot;</dt> 

</dl> <p>Any templates found with the same name in additional subdirectories will also be evaluated.</p>
<p>This option allows one to define templates for specific tasks, such as creating a table, and then use them for changes that perform those tasks. Defaults to the name of the database engine (&quot;pg&quot;, &quot;sqlite&quot;, &quot;mysql&quot;, &quot;oracle&quot;, &quot;firebird&quot;, &quot;vertica&quot;, &quot;exasol&quot;, &quot;snowflake&quot;, &quot;cockroach&quot;, or &quot;clickhouse&quot;).</p> <dl> 
<dt>&quot;--use script=template&quot;</dt> 
<dd>Specify the path to a template for a specific type of script. Defaults to the individual templates and using &quot;--template-name&quot;, found in &quot;--template-directory&quot; and the configuration template directories.</dd> 
<dt>&quot;--with&quot;</dt> 
 
<dt>&quot;--without&quot;</dt> 
<dd>Specify a type of template to generate or not generate.</dd> 
<dt>&quot;-e&quot;</dt> 
 
<dt>&quot;--edit&quot;</dt> 
 
<dt>&quot;--open-editor&quot;</dt> 
<dd>Open the generated change scripts in an editor.</dd> 
<dt>&quot;--no-edit&quot;</dt> 
 
<dt>&quot;--no-open-editor&quot;</dt> 
<dd>Do not open the change scripts in an editor. Useful when &quot;add.open_editor&quot; is true.</dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</dd>
</dl> <h2>Examples</h2>
<p>Add a change to a project and be prompted for a note.</p>

<pre>  sqitch add widgets
</pre>
<p>Add a change and specify the note.</p>

<pre>  sqitch add sprockets --note 'Adds the sprockets table.'
</pre>
<p>Add a change that requires the &quot;users&quot; change from earlier in the plan.</p>

<pre>  sqitch add contacts --requires users -n 'Adds the contacts table'
</pre>
<p>Add a change that requires multiple changes, including the change named &quot;extract&quot; from a completely different Sqitch project named &quot;utilities&quot;:</p>

<pre>  sqitch add coffee -r users -r utilities:extract -n 'Mmmmm...coffee!'
</pre>
<p>Add a change that uses the &quot;createtable&quot; templates to generate the scripts, as well as variables to be used in that template (See &lt;https://justatheory.com/2013/09/sqitch-templating/&gt; for a custom template tutorial):</p>

<pre>  sqitch add corp_widgets --template createtable \
    -s schema=corp -s table=widgets \
    -s column=id -s type=SERIAL \
    -s column=name -s type=TEXT \
    -s column=quantity -s type=INTEGER \
    -n 'Add corp.widgets table.'
</pre>
<p>Add a change only to the plan used by the &quot;vertica&quot; engine in a project:</p>

<pre>  sqitch add --change logs vertica -n 'Adds the logs table to Vertica.'
</pre>
<p>Add a change to just two plans in a project, and generate the scripts only for those plans:</p>

<pre>  sqitch add -a coolfunctions sqlite.plan pg.plan -n 'Adds functions.'
</pre> <h2>Templates</h2>
<p>Sqitch contains a very simple set of templates for generating the deploy, revert, and verify scripts, and you can create more of your own. By default, Sqitch uses system-wide templates installed in <i>$(prefix)/etc/sqitch/templates</i>; call &quot;sqitch --etc-path&quot; to find out where, exactly (e.g., &quot;$(sqitch --etc-path)/templates&quot;). Individual templates may be overridden on a user basis by copying templates to <i>~/.sqitch/templates</i> and making modifications. They may also be overridden by using the &quot;--template-directory&quot; or &quot;--template-name&quot; options, as well as the template-specific options.</p> <h3>Directory Layout</h3>
<p>Sqitch looks for templates in the following directories, and in this order:</p>
<ul> <li>&quot;--template-directory&quot; or &quot;add.template_directory&quot;</li> <li><i>~/.sqitch/templates/</i></li> <li><i>$(prefix)/etc/sqitch/templates</i></li>
</ul>
<p>Each should consist of subdirectories named for the types of scripts to be generated. These should include <i>deploy</i>, <i>revert</i>, and <i>verify</i>, but you can create any number of other directories to create additional scripts that will end up in a directory of the same name.</p>
<p>Each directory should include one or more files ending in <i>.tmpl</i>. The main part of the file name can be anything, but by default Sqitch will look for a file named for the database engine. Use the &quot;--template&quot; option to have Sqitch use a different file.</p>
<p>For example, say you have this directory structure:</p>

<pre>  templates/deploy/pg.tmpl
  templates/deploy/create_table.tmpl
  templates/revert/pg.tmpl
  templates/revert/create_table.tmpl
  templates/test/pg.tmpl
  templates/verify/pg.tmpl
  templates/verify/create_table.tmpl
</pre>
<p>Assuming that you're using the PostgreSQL engine, the code for which is &quot;pg&quot;, when you add a new change like so:</p>

<pre>  sqitch add schema -n 'Creates schema'
</pre>
<p>Sqitch will use the &quot;pg.tmpl&quot; files to create the following files in the top directory configured for the project (See sqitch-configuration for details).</p>

<pre>  deploy/schema.sql
  revert/schema.sql
  test/schema.sql
  verify/schema.sql
</pre>
<p>If you want to use the &quot;create_table&quot; templates, instead, use the &quot;--template&quot; option, like so:</p>

<pre>  sqitch add user_table --template create_table -n 'Create user table'
</pre>
<p>Sqitch will use the &quot;create_table.tmpl&quot; files to create the following files in the top directory configured for the project (See sqitch-configuration for details).</p>

<pre>  deploy/user_table.sql
  revert/user_table.sql
  verify/user_table.sql
</pre>
<p>Note that the &quot;test&quot; file was not created, because no <i>test/create_table.tmpl</i> template file exists.</p> <h3>Syntax</h3>
<p>The syntax of Sqitch templates is the very simple language provided by Template::Tiny, which is limited to:</p>
<dl> 
<dt>&quot;[% %]&quot;</dt> 
<dd>This is the directive syntax. By default, the return value of the expression is output:  <pre>  -- Deploy [% project %]:[% change %] to [% engine %]
    </pre> <p>You can add &quot;-&quot; to the immediate start or end of a directive tag to control the whitespace chomping options:</p>  <pre>  [% IF foo -%]    # remove trailing newline
  We have foo!
  [%- END %]       # remove leading newline
    </pre> </dd> 
<dt>&quot;[% IF %]&quot;</dt> 
 
<dt>&quot;[% IF %] / [% ELSE %]&quot;</dt> 
 
<dt>&quot;[% UNLESS %]&quot;</dt> 
<dd>Conditional blocks:  <pre>  [% IF transactions  %]
  BEGIN;
  [% ELSE %]
  -- No transaction, beware!
  [% END %]
    </pre> </dd> 
<dt>&quot;[% FOREACH item IN list %]&quot;</dt> 
<dd>Loop over a list of values:  <pre>  [% FOREACH item IN requires -%]
  -- requires: [% item %]
  [% END -%]
    </pre> </dd>
</dl>
<p>If this is not sufficient for your needs, simply install Template::Toolkit and all templates will be processed by its more comprehensive features. See the complete Template Toolkit documentation &lt;http://tt2.org/docs/manual/&gt; for details, especially the syntax docs &lt;http://tt2.org/docs/manual/Syntax.html&gt;</p> <h3>Variables</h3>
<p>Sqitch defines five variables for all templates. Any number of additional variables can be added via the &quot;--set&quot; option, like so:</p>

<pre>  sqitch add --set transactions=1 --set schema=foo
</pre>
<p>Any number of variables may be specified in this manner. You may then use those variables in custom templates. Variables that appear multiple times will be passed to the templates as lists of values for which you will likely want to use &quot;[% FOREACH %]&quot;. If the templates do not reference your variables, they will be ignored. Variables may also be specified in a &quot;add.variables&quot; config section (see &quot;Configuration Variables&quot;). Variables specified via &quot;--set&quot; will override configuration variables.</p>
<p>The five core variables are:</p>
<dl> 
<dt>&quot;change&quot;</dt> 
<dd>The name of the change being added.</dd> 
<dt>&quot;engine&quot;</dt> 
<dd>The name of the engine for which the change was added. One of &quot;pg&quot;, &quot;sqlite&quot;, &quot;mysql&quot;, &quot;oracle&quot;, &quot;firebird&quot;, &quot;vertica&quot; &quot;exasol&quot;, &quot;snowflake&quot;, &quot;cockroach&quot;, or &quot;clickhouse&quot;).</dd> 
<dt>&quot;project&quot;</dt> 
<dd>The name of the Sqitch project to which the change was added. The project name is set in the plan by the &quot;&quot;init&quot; command&quot;|sqitch-init&gt;.</dd> 
<dt>&quot;requires&quot;</dt> 
<dd>A list of required changes as passed via one or more instances of the &quot;--requires&quot; option.</dd> 
<dt>&quot;conflicts&quot;</dt> 
<dd>A list of conflicting changes as passed via one or more instances of the &quot;--conflicts&quot; option.</dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;add.all&quot;</dt> 
<dd>Add the change to all the plans in the project. Useful for multi-plan projects in which changes should be kept in sync. May be overridden by &quot;--all&quot;, &quot;--no-all&quot;, or target, engine, and plan file name arguments.</dd> 
<dt>&quot;add.template_directory&quot;</dt> 
<dd>Directory in which to find the templates. Any templates found in this directory take precedence over user- or system-specific templates, and may in turn be overridden by the &quot;--use&quot; option.</dd> 
<dt>&quot;add.template_name&quot;</dt> 
<dd>Name used for template files. Should not include the <i>.tmpl</i> suffix. Overrides the default, which is the name of the database engine, and may in turn be overridden by the &quot;--template&quot; option.</dd> 
<dt>&quot;[add.templates]&quot;</dt> 
<dd>Location of templates of different types. Core templates include:</dd>
</dl> <dl> 
<dt>&quot;add.templates.deploy&quot;</dt> 
 
<dt>&quot;add.templates.revert&quot;</dt> 
 
<dt>&quot;add.templates.verify&quot;</dt> 

</dl> <p>But a custom template type can have its location specified here, as well, such as &quot;add.template.unit_test&quot;. May be overridden by &quot;--use&quot;.</p> <dl> 
<dt>&quot;[add.variables]&quot;</dt> 
<dd>A section defining template variables. Useful if you've customized templates with your own variables and want project-, user-, or system-specific defaults for them.</dd> 
<dt>&quot;add.open_editor&quot;</dt> 
<dd>Boolean indicating if the add command should spawn an editor after generating change scripts. When true, equivalent to passing &quot;--edit&quot;. Defaults off.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
