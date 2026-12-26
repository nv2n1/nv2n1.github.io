---

title: "git-for-each-ref(1)"
name: "git-for-each-ref"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-for-each-ref/"
description: "git-for-each-ref – Output information on each ref"
---

<p>git-for-each-ref – Output information on each ref</p> <h2>SYNOPSIS</h2>
<pre><code>git for-each-ref [--count=&lt;count&gt;] [--shell|--perl|--python|--tcl]
                   [(--sort=&lt;key&gt;)...] [--format=&lt;format&gt;]
                   [--include-root-refs] [--points-at=&lt;object&gt;]
                   [--merged[=&lt;object&gt;]] [--no-merged[=&lt;object&gt;]]
                   [--contains[=&lt;object&gt;]] [--no-contains[=&lt;object&gt;]]
                   [(--exclude=&lt;pattern&gt;)...] [--start-after=&lt;marker&gt;]
                   [ --stdin | (&lt;pattern&gt;...)]</code></pre><h2>DESCRIPTION</h2>
<p>Iterate over all refs that match <i>&lt;pattern&gt;</i> and show them according to the given <i>&lt;format&gt;</i>, after sorting them according to the given set of <i>&lt;key&gt;</i>. If <i>&lt;count&gt;</i> is given, stop after showing that many refs. The interpolated values in <i>&lt;format&gt;</i> can optionally be quoted as string literals in the specified host language allowing their direct evaluation in that language.</p> <h2>OPTIONS</h2>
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
<p>Allows paginating the output by skipping references up to and including the specified marker. When paging, it should be noted that references may be deleted, modified or added between invocations. Output will only yield those references which follow the marker lexicographically. Output begins from the first reference that would come after the marker alphabetically. Cannot be used with <b>--sort=</b><i>&lt;key&gt;</i> or <b>--stdin</b> options, or the <i>&lt;pattern&gt;</i> argument(s) to limit the refs.</p> <h2>FIELD NAMES</h2>
<p>Various values from structured fields in referenced objects can be used to interpolate into the resulting output, or as sort keys.</p>
<p>For all objects, the following names can be used:</p>
<p><b>refname</b></p>
<p>The name of the ref (the part after <b>$GIT_DIR/</b>). For a non-ambiguous short name of the ref append <b>:short</b>. The option <b>core.warnAmbiguousRefs</b> is used to select the strict abbreviation mode. If <b>lstrip=</b><i>&lt;n&gt;</i> (<b>rstrip=</b><i>&lt;n&gt;</i>) is appended, strip <i>&lt;n&gt;</i> slash-separated path components from the front (back) of the refname (e.g. <b>%</b>(<b>refname:lstrip=2</b>) turns <b>refs/tags/foo</b> into <b>foo</b> and <b>%</b>(<b>refname:rstrip=2</b>) turns <b>refs/tags/foo</b> into <b>refs</b>). If <i>&lt;n&gt;</i> is a negative number, strip as many path components as necessary from the specified end to leave <b>-</b><i>&lt;n&gt;</i> path components (e.g. <b>%</b>(<b>refname:lstrip=-2</b>) turns <b>refs/tags/foo</b> into <b>tags/foo</b> and <b>%</b>(<b>refname:rstrip=-1</b>) turns <b>refs/tags/foo</b> into <b>refs</b>). When the ref does not have enough components, the result becomes an empty string if stripping with positive <i>&lt;n&gt;</i>, or it becomes the full refname if stripping with negative <i>&lt;N&gt;</i>. Neither is an error.</p><p><b>strip</b> can be used as a synonym to <b>lstrip</b>.</p> <p><b>objecttype</b></p>
<p>The type of the object (<b>blob</b>, <b>tree</b>, <b>commit</b>, <b>tag</b>).</p>
<p><b>objectsize</b></p>
<p>The size of the object (the same as <i>git cat-file -s</i> reports). Append <b>:disk</b> to get the size, in bytes, that the object takes up on disk. See the note about on-disk sizes in the <i>CAVEATS</i> section below.</p>
<p><b>objectname</b></p>
<p>The object name (aka SHA-1). For a non-ambiguous abbreviation of the object name append <b>:short</b>. For an abbreviation of the object name with desired length append <b>:short=</b><i>&lt;length&gt;</i>, where the minimum length is <b>MINIMUM_ABBREV</b>. The length may be exceeded to ensure unique object names.</p>
<p><b>deltabase</b></p>
<p>This expands to the object name of the delta base for the given object, if it is stored as a delta. Otherwise it expands to the null object name (all zeroes).</p>
<p><b>upstream</b></p>
<p>The name of a local ref which can be considered “upstream” from the displayed ref. Respects <b>:short</b>, <b>:lstrip</b> and <b>:rstrip</b> in the same way as <b>refname</b> above. Additionally respects <b>:track</b> to show &quot;[ahead N, behind M]&quot; and <b>:trackshort</b> to show the terse version: &quot;&gt;&quot; (ahead), &quot;&lt;&quot; (behind), &quot;&lt;&gt;&quot; (ahead and behind), or &quot;=&quot; (in sync). <b>:track</b> also prints &quot;[gone]&quot; whenever unknown upstream ref is encountered. Append <b>:track</b>,nobracket to show tracking information without brackets (i.e &quot;ahead N, behind M&quot;).</p><p>For any remote-tracking branch <b>%</b>(<b>upstream</b>), <b>%</b>(<b>upstream:remotename</b>) and <b>%</b>(<b>upstream:remoteref</b>) refer to the name of the remote and the name of the tracked remote ref, respectively. In other words, the remote-tracking branch can be updated explicitly and individually by using the refspec <b>%</b>(<b>upstream:remoteref</b>)<b>:%</b>(<b>upstream</b>) to fetch from <b>%</b>(<b>upstream:remotename</b>).</p>
<p>Has no effect if the ref does not have tracking information associated with it. All the options apart from <b>nobracket</b> are mutually exclusive, but if used together the last option is selected.</p> <p><b>push</b></p>
<p>The name of a local ref which represents the <b>@</b>{push} location for the displayed ref. Respects <b>:short</b>, <b>:lstrip</b>, <b>:rstrip</b>, <b>:track</b>, <b>:trackshort</b>, <b>:remotename</b>, and <b>:remoteref</b> options as <b>upstream</b> does. Produces an empty string if no <b>@</b>{push} ref is configured.</p>
<p><b>HEAD</b></p>
<p><b>*</b> if <b>HEAD</b> matches current ref (the checked out branch), ' ' otherwise.</p>
<p><b>color</b></p>
<p>Change output color. Followed by <b>:</b><i>&lt;colorname&gt;</i>, where color names are described under Values in the &quot;CONFIGURATION FILE&quot; section of <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). For example, <b>%</b>(<b>color:bold</b> <b>red</b>).</p>
<p><b>align</b></p>
<p>Left-, middle-, or right-align the content between <b>%</b>(<b>align:</b><b>...</b>) and <b>%</b>(<b>end</b>). The &quot;<b>align:</b>&quot; is followed by <b>width=</b><i>&lt;width&gt;</i> and <b>position=</b><i>&lt;position&gt;</i> in any order separated by a comma, where the <i>&lt;position&gt;</i> is either <b>left</b>, <b>right</b> or <b>middle</b>, default being <b>left</b> and <i>&lt;width&gt;</i> is the total length of the content with alignment. For brevity, the &quot;width=&quot; and/or &quot;position=&quot; prefixes may be omitted, and bare <i>&lt;width&gt;</i> and <i>&lt;position&gt;</i> used instead. For instance, <b>%</b>(<b>align:</b><i>&lt;width&gt;</i><b>,</b><i>&lt;position&gt;</i>). If the contents length is more than the width then no alignment is performed. If used with <b>--quote</b> everything in between <b>%</b>(<b>align:</b><b>...</b>) and <b>%</b>(<b>end</b>) is quoted, but if nested then only the topmost level performs quoting.</p>
<p><b>if</b></p>
<p>Used as <b>%</b>(<b>if</b>)<b>...</b><b>%</b>(<b>then</b>)<b>...</b><b>%</b>(<b>end</b>) or <b>%</b>(<b>if</b>)<b>...</b><b>%</b>(<b>then</b>)<b>...</b><b>%</b>(<b>else</b>)<b>...</b><b>%</b>(<b>end</b>). If there is an atom with value or string literal after the <b>%</b>(<b>if</b>) then everything after the <b>%</b>(<b>then</b>) is printed, else if the <b>%</b>(<b>else</b>) atom is used, then everything after %(else) is printed. We ignore space when evaluating the string before <b>%</b>(<b>then</b>), this is useful when we use the <b>%</b>(<b>HEAD</b>) atom which prints either &quot;<b>*</b>&quot; or &quot; &quot; and we want to apply the <i>if</i> condition only on the <b>HEAD</b> ref. Append &quot;<b>:equals=</b><i>&lt;string&gt;</i>&quot; or &quot;<b>:notequals=</b><i>&lt;string&gt;</i>&quot; to compare the value between the <b>%</b>(<b>if:</b><b>...</b>) and <b>%</b>(<b>then</b>) atoms with the given string.</p>
<p><b>symref</b></p>
<p>The ref which the given symbolic ref refers to. If not a symbolic ref, nothing is printed. Respects the <b>:short</b>, <b>:lstrip</b> and <b>:rstrip</b> options in the same way as <b>refname</b> above.</p>
<p><b>signature</b></p>
<p>The GPG signature of a commit.</p>
<p><b>signature:grade</b></p>
<p>Show</p><p><b>G</b></p>
<p>for a good (valid) signature</p>
<p><b>B</b></p>
<p>for a bad signature</p>
<p><b>U</b></p>
<p>for a good signature with unknown validity</p>
<p><b>X</b></p>
<p>for a good signature that has expired</p>
<p><b>Y</b></p>
<p>for a good signature made by an expired key</p>
<p><b>R</b></p>
<p>for a good signature made by a revoked key</p>
<p><b>E</b></p>
<p>if the signature cannot be checked (e.g. missing key)</p>
<p><b>N</b></p>
<p>for no signature.</p> <p><b>signature:signer</b></p>
<p>The signer of the GPG signature of a commit.</p>
<p><b>signature:key</b></p>
<p>The key of the GPG signature of a commit.</p>
<p><b>signature:fingerprint</b></p>
<p>The fingerprint of the GPG signature of a commit.</p>
<p><b>signature:primarykeyfingerprint</b></p>
<p>The primary key fingerprint of the GPG signature of a commit.</p>
<p><b>signature:trustlevel</b></p>
<p>The trust level of the GPG signature of a commit. Possible outputs are <b>ultimate</b>, <b>fully</b>, <b>marginal</b>, <b>never</b> and <b>undefined</b>.</p>
<p><b>worktreepath</b></p>
<p>The absolute path to the worktree in which the ref is checked out, if it is checked out in any linked worktree. Empty string otherwise.</p>
<p><b>ahead-behind:</b><i>&lt;commit-ish&gt;</i></p>
<p>Two integers, separated by a space, demonstrating the number of commits ahead and behind, respectively, when comparing the output ref to the <i>&lt;committish&gt;</i> specified in the format.</p>
<p><b>is-base:</b><i>&lt;commit-ish&gt;</i></p>
<p>In at most one row, (<i>&lt;commit-ish&gt;</i>) will appear to indicate the ref that is most likely the ref used as a starting point for the branch that produced <i>&lt;commit-ish&gt;</i>. This choice is made using a heuristic: choose the ref that minimizes the number of commits in the first-parent history of <i>&lt;commit-ish&gt;</i> and not in the first-parent history of the ref.</p><p>For example, consider the following figure of first-parent histories of several refs:</p>
 <pre>*--*--*--*--*--* refs/heads/A
\
 \
  *--*--*--* refs/heads/B
   \     \
    \     \
     *     * refs/heads/C
      \
       \
        *--* refs/heads/D</pre> <p>Here, if <b>A</b>, <b>B</b>, and <b>C</b> are the filtered references, and the format string is <b>%</b>(<b>refname</b>)<b>:%</b>(<b>is-base:D</b>), then the output would be</p>
 <pre>refs/heads/A:
refs/heads/B:(D)
refs/heads/C:</pre> <p>This is because the first-parent history of <b>D</b> has its earliest intersection with the first-parent histories of the filtered refs at a common first-parent ancestor of <b>B</b> and <b>C</b> and ties are broken by the earliest ref in the sorted order.</p>
<p>Note that this token will not appear if the first-parent history of <i>&lt;commit-ish&gt;</i> does not intersect the first-parent histories of the filtered refs.</p> <p><b>describe</b>[<b>:</b><i>&lt;option&gt;</i><b>,</b>...]</p>
<p>A human-readable name, like <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1); empty string for undescribable commits. The <b>describe</b> string may be followed by a colon and one or more comma-separated options.</p><p><b>tags=</b><i>&lt;bool-value&gt;</i></p>
<p>Instead of only considering annotated tags, consider lightweight tags as well; see the corresponding option in <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1) for details.</p>
<p><b>abbrev=</b><i>&lt;number&gt;</i></p>
<p>Use at least <i>&lt;number&gt;</i> hexadecimal digits; see the corresponding option in <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1) for details.</p>
<p><b>match=</b><i>&lt;pattern&gt;</i></p>
<p>Only consider tags matching the <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) <i>&lt;pattern&gt;</i>, excluding the <b>refs/tags/</b> prefix; see the corresponding option in <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1) for details.</p>
<p><b>exclude=</b><i>&lt;pattern&gt;</i></p>
<p>Do not consider tags matching the <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) <i>&lt;pattern&gt;</i>, excluding the <b>refs/tags/</b> prefix; see the corresponding option in <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1) for details.</p> <p>In addition to the above, for commit and tag objects, the header field names (<b>tree</b>, <b>parent</b>, <b>object</b>, <b>type</b>, and <b>tag</b>) can be used to specify the value in the header field. Fields <b>tree</b> and <b>parent</b> can also be used with modifier <b>:short</b> and <b>:short=</b><i>&lt;length&gt;</i> just like <b>objectname</b>.</p>
<p>For commit and tag objects, the special <b>creatordate</b> and <b>creator</b> fields will correspond to the appropriate date or name-email-date tuple from the <b>committer</b> or <b>tagger</b> fields depending on the object type. These are intended for working on a mix of annotated and lightweight tags.</p>
<p>For tag objects, a <b>fieldname</b> prefixed with an asterisk (<b>*</b>) expands to the <b>fieldname</b> value of the peeled object, rather than that of the tag object itself.</p>
<p>Fields that have name-email-date tuple as its value (<b>author</b>, <b>committer</b>, and <b>tagger</b>) can be suffixed with <b>name</b>, <b>email</b>, and <b>date</b> to extract the named component. For email fields (<b>authoremail</b>, <b>committeremail</b> and <b>taggeremail</b>), <b>:trim</b> can be appended to get the email without angle brackets, and <b>:localpart</b> to get the part before the <b>@</b> symbol out of the trimmed email. In addition to these, the <b>:mailmap</b> option and the corresponding <b>:mailmap</b>,trim and <b>:mailmap</b>,localpart can be used (order does not matter) to get values of the name and email according to the .mailmap file or according to the file set in the mailmap.file or mailmap.blob configuration variable (see <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5)).</p>
<p>The raw data in an object is <b>raw</b>.</p>
<p><b>raw:size</b></p>
<p>The raw data size of the object.</p>
<p>Note that <b>--format=%</b>(<b>raw</b>) can not be used with <b>--python</b>, <b>--shell</b>, <b>--tcl</b>, because such language may not support arbitrary binary data in their string variable type.</p>
<p>The message in a commit or a tag object is <b>contents</b>, from which <b>contents:</b><i>&lt;part&gt;</i> can be used to extract various parts out of:</p>
<p><b>contents:size</b></p>
<p>The size in bytes of the commit or tag message.</p>
<p><b>contents:subject</b></p>
<p>The first paragraph of the message, which typically is a single line, is taken as the &quot;subject&quot; of the commit or the tag message. Instead of <b>contents:subject</b>, field <b>subject</b> can also be used to obtain same results. <b>:sanitize</b> can be appended to <b>subject</b> for subject line suitable for filename.</p>
<p><b>contents:body</b></p>
<p>The remainder of the commit or the tag message that follows the &quot;subject&quot;.</p>
<p><b>contents:signature</b></p>
<p>The optional GPG signature of the tag.</p>
<p><b>contents:lines=</b><i>&lt;n&gt;</i></p>
<p>The first <i>&lt;n&gt;</i> lines of the message.</p>
<p>Additionally, the trailers as interpreted by <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1) are obtained as <b>trailers</b>[<b>:</b><i>&lt;option&gt;</i><b>,</b>...] (or by using the historical alias <b>contents:trailers</b>[<b>:</b><i>&lt;option&gt;</i><b>,</b>...]). For valid <i>&lt;option&gt;</i> values see <b>trailers</b> section of <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).</p>
<p>For sorting purposes, fields with numeric values sort in numeric order (<b>objectsize</b>, <b>authordate</b>, <b>committerdate</b>, <b>creatordate</b>, <b>taggerdate</b>). All other fields are used to sort in their byte-value order.</p>
<p>There is also an option to sort by versions, this can be done by using the fieldname <b>version:refname</b> or its alias <b>v:refname</b>.</p>
<p>In any case, a field name that refers to a field inapplicable to the object referred by the ref does not cause an error. It returns an empty string instead.</p>
<p>As a special case for the date-type fields, you may specify a format for the date by adding <b>:</b> followed by date format name (see the values the <b>--date</b> option to <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) takes). If this formatting is provided in a <b>--sort</b> key, references will be sorted according to the byte-value of the formatted string rather than the numeric value of the underlying timestamp.</p>
<p>Some atoms like <b>%</b>(<b>align</b>) and <b>%</b>(<b>if</b>) always require a matching <b>%</b>(<b>end</b>). We call them &quot;opening atoms&quot; and sometimes denote them as <b>%</b>(<b>$open</b>).</p>
<p>When a scripting language specific quoting is in effect, everything between a top-level opening atom and its matching %(end) is evaluated according to the semantics of the opening atom and only its result from the top-level is quoted.</p> <h2>EXAMPLES</h2>
<p>An example directly producing formatted text. Show the most recent 3 tagged commits:</p>
 <pre>#!/bin/sh
git for-each-ref --count=3 --sort='-*authordate' \
`--format='From: %(*authorname) %(*authoremail)
Subject: %(*subject)
Date: %(*authordate)
Ref: %(*refname)
%(*body)
' 'refs/tags'</pre> 
<p>A simple example showing the use of shell eval on the output, demonstrating the use of <b>--shell</b>. List the prefixes of all heads:</p>
 <pre>#!/bin/sh
git for-each-ref --shell --format=&quot;ref=%(refname)&quot; refs/heads | \
while read entry
do
        eval &quot;$entry&quot;
        echo `dirname $ref`
done</pre> 
<p>A bit more elaborate report on tags, demonstrating that the format may be an entire script:</p>
 <pre>#!/bin/sh
fmt='
        r=%(refname)
        t=%(*objecttype)
        T=${r#refs/tags/}
        o=%(*objectname)
        n=%(*authorname)
        e=%(*authoremail)
        s=%(*subject)
        d=%(*authordate)
        b=%(*body)
        kind=Tag
        if test &quot;z$t&quot; = z
        then
                # could be a lightweight tag
                t=%(objecttype)
                kind=&quot;Lightweight tag&quot;
                o=%(objectname)
                n=%(authorname)
                e=%(authoremail)
                s=%(subject)
                d=%(authordate)
                b=%(body)
        fi
        echo &quot;$kind $T points at a $t object $o&quot;
        if test &quot;z$t&quot; = zcommit
        then
                echo &quot;The commit was authored by $n $e
at $d, and titled
    $s
Its message reads as:
&quot;
                echo &quot;$b&quot; | sed -e &quot;s/^/    /&quot;
                echo
        fi
'
eval=`git for-each-ref --shell --format=&quot;$fmt&quot; \
        --sort='*objecttype' \
        --sort=-taggerdate \
        refs/tags`
eval &quot;$eval&quot;</pre> 
<p>An example to show the usage of <b>%</b>(<b>if</b>)<b>...</b><b>%</b>(<b>then</b>)<b>...</b><b>%</b>(<b>else</b>)<b>...</b><b>%</b>(<b>end</b>). This prefixes the current branch with a star.</p>
 <pre>git for-each-ref --format=&quot;%(if)%(HEAD)%(then)* %(else)  %(end)%(refname:short)&quot; refs/heads/</pre> 
<p>An example to show the usage of <b>%</b>(<b>if</b>)<b>...</b><b>%</b>(<b>then</b>)<b>...</b><b>%</b>(<b>end</b>). This prints the authorname, if present.</p>
 <pre>git for-each-ref --format=&quot;%(refname)%(if)%(authorname)%(then) Authored by: %(authorname)%(end)&quot;</pre>  <h2>CAVEATS</h2>
<p>Note that the sizes of objects on disk are reported accurately, but care should be taken in drawing conclusions about which refs or objects are responsible for disk usage. The size of a packed non-delta object may be much larger than the size of objects which delta against it, but the choice of which object is the base and which is the delta is arbitrary and is subject to change during a repack.</p>
<p>Note also that multiple copies of an object may be present in the object database; in this case, it is undefined which copy’s size or delta base will be reported.</p> <h2>NOTES</h2>
<p>When combining multiple <b>--contains</b> and <b>--no-contains</b> filters, only references that contain at least one of the <b>--contains</b> commits and contain none of the <b>--no-contains</b> commits are shown.</p>
<p>When combining multiple <b>--merged</b> and <b>--no-merged</b> filters, only references that are reachable from at least one of the <b>--merged</b> commits and from none of the <b>--no-merged</b> commits are shown.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-show-ref/">git-show-ref</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
