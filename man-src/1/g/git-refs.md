---
title: "git-refs(1)"
name: "git-refs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-refs/"
description: "git-refs – Low-level access to refs"
---

<p>git-refs – Low-level access to refs</p> <h2>SYNOPSIS</h2>
<pre><code>git refs migrate --ref-format=&lt;format&gt; [--no-reflog] [--dry-run]
git refs verify [--strict] [--verbose]
git refs list [--count=&lt;count&gt;] [--shell|--perl|--python|--tcl]
                   [(--sort=&lt;key&gt;)...] [--format=&lt;format&gt;]
                   [--include-root-refs] [--points-at=&lt;object&gt;]
                   [--merged[=&lt;object&gt;]] [--no-merged[=&lt;object&gt;]]
                   [--contains[=&lt;object&gt;]] [--no-contains[=&lt;object&gt;]]
                   [(--exclude=&lt;pattern&gt;)...] [--start-after=&lt;marker&gt;]
                   [ --stdin | (&lt;pattern&gt;...)]
git refs exists &lt;ref&gt;
git refs optimize [--all] [--no-prune] [--auto] [--include &lt;pattern&gt;] [--exclude &lt;pattern&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command provides low-level access to refs.</p> <h2>COMMANDS</h2>
<p><b>migrate</b></p>
<p>Migrate ref store between different formats.</p>
<p><b>verify</b></p>
<p>Verify reference database consistency.</p>
<p>list</p>
<p>List references in the repository with support for filtering, formatting, and sorting. This subcommand is an alias for <b><a href="/docs/linux/man/1-git-for-each-ref/">git-for-each-ref</a></b>(1) and offers identical functionality.</p>
<p>exists</p>
<p>Check whether the given reference exists. Returns an exit code of 0 if it does, 2 if it is missing, and 1 in case looking up the reference failed with an error other than the reference being missing. This does not verify whether the reference resolves to an actual object.</p>
<p>optimize</p>
<p>Optimizes references to improve repository performance and reduce disk usage. This subcommand is an alias for <b><a href="/docs/linux/man/1-git-pack-refs/">git-pack-refs</a></b>(1) and offers identical functionality.</p> <h2>OPTIONS</h2>
<p>The following options are specific to <b>git</b> <b>refs</b> <b>migrate</b>:</p>
<p><b>--ref-format=</b><i>&lt;format&gt;</i></p>
<p>The ref format to migrate the ref store to. Can be one of:</p><p><b>files</b></p>
<p>for loose files with packed-refs. This is the default.</p>
<p><b>reftable</b></p>
<p>for the reftable format.</p> <p><b>--dry-run</b></p>
<p>Perform the migration, but do not modify the repository. The migrated refs will be written into a separate directory that can be inspected separately. The name of the directory will be reported on stdout. This can be used to double check that the migration works as expected before performing the actual migration.</p>
<p><b>--reflog</b>, <b>--no-reflog</b></p>
<p>Choose between migrating the reflog data to the new backend, and discarding them. The default is &quot;--reflog&quot;, to migrate.</p>
<p>The following options are specific to <b>git</b> <b>refs</b> <b>verify</b>:</p>
<p><b>--strict</b></p>
<p>Enable stricter error checking. This will cause warnings to be reported as errors. See <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1).</p>
<p><b>--verbose</b></p>
<p>When verifying the reference database consistency, be chatty.</p>
<p>The following options are specific to <i>git refs list</i>:</p>
<p><i>&lt;pattern&gt;</i>...</p>
<p>If one or more <i>&lt;pattern&gt;</i> parameters are given, only refs are shown that match against at least one pattern, either using <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) or literally, in the latter case matching completely or from the beginning up to a slash.</p>
<p><b>--stdin</b></p>
<p>The list of patterns is read from standard input instead of from the argument list.</p>
<p><b>--count=</b><i>&lt;count&gt;</i></p>
<p>Stop after showing <i>&lt;count&gt;</i> refs.</p>
<p><b>--sort=</b><i>&lt;key&gt;</i></p>
<p>Sort on the field name <i>&lt;key&gt;</i>. Prefix <b>-</b> to sort in descending order of the value. When unspecified, <b>refname</b> is used. You may use the <b>--sort=</b><i>&lt;key&gt;</i> option multiple times, in which case the last key becomes the primary key.</p>
<p><b>--format</b>[<b>=</b><i>&lt;format&gt;</i>]</p>
<p>A string that interpolates <b>%</b>(<b>fieldname</b>) from a ref being shown and the object it points at. In addition, the string literal <b>%%</b> renders as <b>%</b> and <b>%xx</b> - where <b>xx</b> are hex digits - renders as the character with hex code <b>xx</b>. For example, <b>%00</b> interpolates to <b>\0</b> (<i>NUL</i>), <b>%09</b> to <b>\t</b> (<i>TAB</i>), and <b>%0a</b> to <b>\n</b> (<i>LF</i>).</p>
<p>When unspecified, <i>&lt;format&gt;</i> defaults to <b>%</b>(<b>objectname</b>) <b>SPC</b> <b>%</b>(<b>objecttype</b>) <b>TAB</b> <b>%</b>(<b>refname</b>).</p>
<p><b>--color</b>[<b>=</b><i>&lt;when&gt;</i>]</p>
<p>Respect any colors specified in the <b>--format</b> option. The <i>&lt;when&gt;</i> field must be one of <b>always</b>, <b>never</b>, or <b>auto</b> (if <i>&lt;when&gt;</i> is absent, behave as if <b>always</b> was given).</p>
<p><b>--shell</b>, <b>--perl</b>, <b>--python</b>, <b>--tcl</b></p>
<p>If given, strings that substitute <b>%</b>(<b>fieldname</b>) placeholders are quoted as string literals suitable for the specified host language. This is meant to produce a scriptlet that can directly be &quot;eval&quot;ed.</p>
<p><b>--points-at=</b><i>&lt;object&gt;</i></p>
<p>Only list refs which points at the given object.</p>
<p><b>--merged</b>[<b>=</b><i>&lt;object&gt;</i>]</p>
<p>Only list refs whose tips are reachable from the specified commit (<b>HEAD</b> if not specified).</p>
<p><b>--no-merged</b>[<b>=</b><i>&lt;object&gt;</i>]</p>
<p>Only list refs whose tips are not reachable from <i>&lt;object&gt;</i>(<b>HEAD</b> if not specified).</p>
<p><b>--contains</b>[<b>=</b><i>&lt;object&gt;</i>]</p>
<p>Only list refs which contain <i>&lt;object&gt;</i>(<b>HEAD</b> if not specified).</p>
<p><b>--no-contains</b>[<b>=</b><i>&lt;object&gt;</i>]</p>
<p>Only list refs which don’t contain <i>&lt;object&gt;</i> (<b>HEAD</b> if not specified).</p>
<p><b>--ignore-case</b></p>
<p>Sorting and filtering refs are case insensitive.</p>
<p><b>--omit-empty</b></p>
<p>Do not print a newline after formatted refs where the format expands to the empty string.</p>
<p><b>--exclude=</b><i>&lt;excluded-pattern&gt;</i></p>
<p>If one or more <b>--exclude</b> options are given, only refs which do not match any <i>&lt;excluded-pattern&gt;</i> parameters are shown. Matching is done using the same rules as <i>&lt;pattern&gt;</i> above.</p>
<p><b>--include-root-refs</b></p>
<p>List root refs (<b>HEAD</b> and pseudorefs) apart from regular refs.</p>
<p><b>--start-after=</b><i>&lt;marker&gt;</i></p>
<p>Allows paginating the output by skipping references up to and including the specified marker. When paging, it should be noted that references may be deleted, modified or added between invocations. Output will only yield those references which follow the marker lexicographically. Output begins from the first reference that would come after the marker alphabetically. Cannot be used with <b>--sort=</b><i>&lt;key&gt;</i> or <b>--stdin</b> options, or the <i>&lt;pattern&gt;</i> argument(s) to limit the refs.</p>
<p>The following options are specific to <i>git refs optimize</i>:</p>
<p>--all</p>
<p>The command by default packs all tags and refs that are already packed, and leaves other refs alone. This is because branches are expected to be actively developed and packing their tips does not help performance. This option causes all refs to be packed as well, with the exception of hidden refs, broken refs, and symbolic refs. Useful for a repository with many branches of historical interests.</p>
<p>--no-prune</p>
<p>The command usually removes loose refs under <b>$GIT_DIR/refs</b> hierarchy after packing them. This option tells it not to.</p>
<p>--auto</p>
<p>Pack refs as needed depending on the current state of the ref database. The behavior depends on the ref format used by the repository and may change in the future.</p>
<p>•&quot;files&quot;: Loose references are packed into the <b>packed-refs</b> file based on the ratio of loose references to the size of the <b>packed-refs</b> file. The bigger the <b>packed-refs</b> file, the more loose references need to exist before we repack.</p>

<p>•&quot;reftable&quot;: Tables are compacted such that they form a geometric sequence. For two tables N and N+1, where N+1 is newer, this maintains the property that N is at least twice as big as N+1. Only tables that violate this property are compacted.</p> <p>--include &lt;pattern&gt;</p>
<p>Pack refs based on a <b>glob</b>(<b>7</b>) pattern. Repetitions of this option accumulate inclusion patterns. If a ref is both included in <b>--include</b> and <b>--exclude</b>, <b>--exclude</b> takes precedence. Using <b>--include</b> will preclude all tags from being included by default. Symbolic refs and broken refs will never be packed. When used with <b>--all</b>, it will be a noop. Use <b>--no-include</b> to clear and reset the list of patterns.</p>
<p>--exclude &lt;pattern&gt;</p>
<p>Do not pack refs matching the given <b>glob</b>(<b>7</b>) pattern. Repetitions of this option accumulate exclusion patterns. Use <b>--no-exclude</b> to clear and reset the list of patterns. If a ref is already packed, including it with <b>--exclude</b> will not unpack it.</p><p>When used with <b>--all</b>, pack only loose refs which do not match any of the provided <b>--exclude</b> patterns.</p>
<p>When used with <b>--include</b>, refs provided to <b>--include</b>, minus refs that are provided to <b>--exclude</b> will be packed.</p> <h2>KNOWN LIMITATIONS</h2>
<p>The ref format migration has several known limitations in its current form:</p>

<p>•It is not possible to migrate repositories that have worktrees.</p>

<p>•There is no way to block concurrent writes to the repository during an ongoing migration. Concurrent writes can lead to an inconsistent migrated state. Users are expected to block writes on a higher level. If your repository is registered for scheduled maintenance, it is recommended to unregister it first with <a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a>(1).</p>
<p>These limitations may eventually be lifted.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
