---

title: "mdoc-update(1)"
name: "mdoc-update"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdoc-update/"
description: "mdoc update – mdoc(5) documentation format support"
---

<p>mdoc update – <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5) documentation format support</p> <h2>SYNOPSIS</h2>
<pre><code>mdoc update [OPTIONS]* ASSEMBLIES</code></pre><h2>DESCRIPTION</h2>
<p><b>mdoc update</b> is responsible for the following:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Creating documentation stubs based on <i>ASSEMBLIES</i>. The stub-creation process will create new <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5) XML files for each type within <i>ASSEMBLIES</i>, and provide documentation stubs for each member of those types.</dd> 
<dt><b>*</b></dt> 
<dd>Update documentation stubs based on <i>ASSEMBLIES</i>. Existing <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5) documentation can be updated to reflect changes within <i>ASSEMBLIES</i>, such as added types and members, while preserving existing documentation. <p>In some limited circumstances, renames will be tracked, minimizing the documentation burden when e.g. a parameter is renamed.</p> </dd>
</dl>
<p><b>mdoc update</b> does not rely on documentation found within source code, though it can import XML Documentation Comments via the <b>-i</b> option.</p>
<p>See <b><a href="/docs/linux/man/1-mdoc/">mdoc</a></b>(1) and <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5) for more information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--delete</b></dt> 
<dd>Allow <b>mdoc update</b> to delete members from documentation files. The only members deleted are members which are no longer present within <i>ASSEMBLIES</i> and are not present in any other assembly versions. <p>If a type is no longer present, the documentation file is <i>not</i> deleted, but is instead <i>renamed</i> to have a <b>.remove </b> extension.</p> <p>Version detection is done with the <i>//AssemblyVersion</i> elements; if there are no <i>//AssemblyVersion</i> elements for a given <i>&lt;Type&gt;</i> or <i>&lt;Member/&gt;</i>, then the <i>&lt;Type&gt;</i> will be renamed and/or the <i>&lt;Member/&gt;</i> will be removed.</p> </dd> 
<dt><b>--exceptions</b>[=<i>SOURCES</i>]</dt> 
<dd>EXPERIMENTAL. This is not 100% reliable, but is intended to serve as an aid for documentation writers. <p>Inspect member bodies to determine what exceptions can be generated from the member.</p> <p><i>SOURCES</i> is an optional comma-separated list of the following sources that should be searched for exceptions:</p>  <pre>        added   Only generate &lt;exception/&gt; elements for members 
                  added during the current program execution.
                  This keeps mdoc-update from re-generating
                  &lt;exception/&gt; elements for all members (and thus
                  prevents re-insertion for members that had the
                  &lt;exception/&gt; elements removed).
        all     Find exceptions created in the member itself, 
                  references to members in the same assembly, 
                  and references to members in dependent 
                  assemblies.
        asm     Find exceptions created in the member itself and
                  references to members within the same assembly
                  as the member.
        depasm  Find exceptions created in the member itself and
                  references to members within dependent 
                  assemblies.</pre> <p>If <i>SOURCES</i> isn't provided (the default), then only exceptions created within the member itself will be documented.</p> <p>LIMITATIONS: Exception searching is currently implemented by looking for the exception types that are explicitly created based on the known compile-time types. This has the following limitations:</p> </dd>
</dl> <dl> 
<dt><b>*</b></dt> 
<dd>This will not find exceptions which are implicit to the IL, such as NullReferenceException and IndexOutOfRangeException.</dd> 
<dt><b>*</b></dt> 
<dd>This will find exceptions which are <i>not</i> thrown, e.g. <pre>    public void CreateAnException ()
    {
        Exception e = new Exception ();
    }
    </pre> </dd> 
<dt><b>*</b></dt> 
<dd>This will not &quot;follow&quot; delegate and interface calls: <pre>    public void UsesDelegates ()
    {
        Func&lt;int, int&gt; a = x =&gt; {throw new Exception ();};
        a (4);
    }
    </pre> The function <i>UsesDelegates()</i> won't have any exceptions documented.</dd> 
<dt><b>*</b></dt> 
<dd>This will find exceptions which &quot;cannot happen&quot;, such as ArgumentNullExceptions for arguments which are &quot;known&quot; to be non-null: <pre>    public void A ()
    {
        B (&quot;this parameter isn't null&quot;);
    }
    public void B (string s)
    {
        if (s == null)
            throw new ArgumentNullException (&quot;s&quot;);
    }
    </pre> For the above, if <b>--exceptions=asm</b> is provided then <i>A()</i> will be documented as throwing an ArgumentNullException, which cannot happen.</dd>
</dl> <dl> 
<dt><b>-f</b>=<i>FLAG</i></dt> 
<dd>Specify a flag to alter behavior. Valid flags include:</dd>
</dl> <dl> 
<dt><b>no-assembly-versions</b></dt> 
<dd>See the <b>-fno-assembly-versions</b> documentation, below.</dd>
</dl> <dl> 
<dt><b>-fno-assembly-versions</b></dt> 
<dd>Do not generate <i>/Type/AssemblyInfo/AssemblyVersion</i> and <i>/Type/Members/Member/AssemblyInfo</i> elements. <p>This is useful to prevent &quot;churn&quot; during updates. Normally, if a type or member hasn't changed but the assembly version has changed, then all types and members will be updated to include a new <i>//AssemblyVersion</i> element, thus increasing the amount of changes that need review before committing (assuming all changes are actually reviewed before commit).</p> <p>WARNING: This <i>will</i> interact badly with the <b>--delete</b> option, as <b>--delete</b> uses the <i>//AssemblyVersion</i> elements to track version changes. Thus, if you have a member which is present in an early assembly version and is removed in a subsequent assembly version, such as <i>System.Text.UTF8Encoding.GetBytes(string)</i> (which is present in .NET 1.0 but not in .NET 2.0), then the member will be removed when the <b>--delete -fno-assembly-versions</b> options are specified, the member was present in an earlier version of the assembly, and the current version of the assembly does not contain the member.</p> <p>Consequently, this option should <i>only</i> be specified if types and members will <i>never</i> be removed from an assembly.</p> </dd> 
<dt><b>-i</b>, <b>--import</b>=<i>FILE</i></dt> 
<dd>Import documentation found within <i>FILE</i>. <p><i>FILE</i> may contain either <i>csc /doc</i> XML or <i>ECMA-335</i> XML.</p> </dd> 
<dt><b>-L</b>, <b>--lib</b>=<i>DIRECTORY</i></dt> 
<dd>Add <i>DIRECTORY</i> to the assembly search path, so that dependencies of <i>ASSEMBLIES</i> can be found without documenting those assemblies.</dd> 
<dt><b>-o</b>, <b>--out</b>=<i>DIRECTORY</i></dt> 
<dd>Place the generated stubs into <i>DIRECTORY</i>. <p>When updating documentation, <i>DIRECTORY</i> is also the source directory.</p> </dd> 
<dt><b>-r</b>=<i>ASSEMBLY</i></dt> 
<dd><i>ASSEMBLY</i> is a dependency for one of <i>ASSEMBLIES</i> which should <i>not</i> be documented but is required to process one of <i>ASSEMBLIES</i>. Add the directory containing <i>ASSEMBLY</i> to the assembly search path. <p>This option is equivalent to specifying <b>-L</b> `<i>dirname</i> ASSEMBLY`.</p> </dd> 
<dt><b>--since</b>=<i>VERSION</i></dt> 
<dd>When <i>updating</i> documentation for an assembly, if a type or member is encountered which didn't exist in the previous version of the assembly a <b>&lt;since version=&quot;</b><i>VERSION</i><b>&quot;/&gt;</b> element will be inserted.</dd> 
<dt><b>--type</b>=<i>TYPE</i></dt> 
<dd>Only update documentation for the type <i>TYPE</i>.</dd> 
<dt><b>-h, -?, --help</b></dt> 
<dd>Display a help message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mdoc/">mdoc</a>(1), <a href="/docs/linux/man/5-mdoc/">mdoc</a>(5), <a href="/docs/linux/man/1-mdoc-assemble/">mdoc-assemble</a>(1), <a href="/docs/linux/man/1-mdoc-export-html/">mdoc-export-html</a>(1), <a href="/docs/linux/man/1-mdoc-validate/">mdoc-validate</a>(1),</p> <h2>MAILING LISTS</h2>
<dl> 
<dt>Visit http://lists.ximian.com/mailman/listinfo/mono-docs-list for details.</dt> 

</dl> <h2>WEB SITE</h2>
<p>Visit http://www.mono-project.com for details</p>
