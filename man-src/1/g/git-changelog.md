---

title: "git-changelog(1)"
name: "git-changelog"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-changelog/"
description: "git-changelog – Generate a changelog report"
---

<p><b>git-changelog</b> - Generate a changelog report</p> <h2>SYNOPSIS</h2>
<pre><code>git-changelog [options] [&lt;file&gt;]
git-changelog {-h | --help | ?}</code></pre><h2>DESCRIPTION</h2>

<p>You could customize the changelog format via some git config options.</p>
<ul> <li><b>git config changelog.format $format</b> controls the format of each commit. It will be passed as <b>git log --pretty=format:$format</b>. The default value is ` * %s`.</li> <li><b>git config changelog.mergeformat $format</b> is like changelog.format but only used when <b>--merges-only</b> is specified. The default value is <b>* %s%n%w(64,4,4)%b</b>.</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<p>&lt;file&gt;</p>
<p>The name of the output file. By default the new file will be <i>History.md</i> unless an existing changelog is detected in which case the existing file will be updated.</p>
<p>-a, --all</p>

<p>-l, --list</p>
<p>Show commits in list format (without titles, dates).</p>
<p>-t, --tag</p>
<p>Specify a tag label to use for most-recent (untagged) commits.</p>
<p>-f, --final-tag</p>
<p>When specifying a range, the newest tag at which point commit retrieval will end. Commits will be returned from the very first commit until the final tag unless a start tag is also specified.</p>
<p>-s, --start-tag</p>
<p>When specifying a range, the oldest tag to retrieve commits from. Commits will be returned from the start tag to now unless a final tag is also specified.</p>
<p>--start-commit</p>
<p>Like the --start-tag but specify the oldest commit instead of tag. Note that the specified commit will be contained in the changelog.</p>
<p>-n, --no-merges</p>
<p>Filters out merge commits (commits with more than 1 parent) from generated changelog.</p>
<p>-m, --merges-only</p>
<p>Uses only merge commits (commits with more than 1 parent) for generated changelog. It also changes the default format to include the merge commit messages body, as on github the commits subject line only contains the branch name but no information about the content of the merge.</p>
<p>-p, --prune-old</p>
<p>Replace existing changelog entirely with newly generated content, thereby disabling the default behavior of appending the content of any detected changelog to the end of newly generated content.</p>
<p>-x, --stdout</p>
<p>Write output to stdout instead of to a new changelog file.</p>
<p>-h, --help, ?</p>
<p>Show a help message with basic usage information.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Updating existing file or creating a new <i>History.md</i> file with pretty formatted output:</dt> 
 
<dt>Listing commits from the current version:</dt> 
 
<dt>Listing a range of commits from 2.1.0 to now:</dt> 
 
<dt>Listing a pretty formatted version of the same:</dt> 
 
<dt>Listing a range of commits from initial commit to 2.1.0:</dt> 
 
<dt>Listing a pretty formatted range of commits between 0.5.0 and 1.0.0:</dt> 
 
<dt>Listing a pretty formatted range of commits between 0b97430 and 1.0.0:</dt> 
 
<dt>Specifying a file for output:</dt> 
 
<dt>And if an existing Changelog exists, replace its contents entirely:</dt> 

</dl> <h2>AUTHOR</h2>
<p>Written by Mark Eissler &lt;<i>mark@mixtur.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
