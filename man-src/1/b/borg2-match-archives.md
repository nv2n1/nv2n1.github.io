---
title: "borg2-match-archives(1)"
name: "borg2-match-archives"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-match-archives/"
description: "borg-match-archives – Details regarding match-archives"
---

<p>borg-match-archives - Details regarding match-archives</p> <h2>DESCRIPTION</h2>
<p>The <b>--match-archives</b> option matches a given pattern against the list of all archives in the repository. It can be given multiple times; an archive is only considered if it matches all given patterns.</p>
<p>Commands that also accept an archive NAME as a positional argument treat that NAME like an additional pattern, so NAME and <b>--match-archives</b> can be combined to narrow down the selection, e.g. <b>borg prune home -a host:myhost</b>. NAME accepts the same prefixes as the patterns below, e.g. <b>borg info aid:1234abcd</b>.</p>
<p>The patterns can have a prefix of:</p> <ul> <li>name: pattern match on the archive name (default)</li> <li>aid: prefix match on the archive id (only one result allowed)</li> <li>user: exact match on the username who created the archive</li> <li>host: exact match on the hostname where the archive was created</li> <li>tags: match archives having all the given tags (comma-separated, e.g. tags:TAG1,TAG2)</li> <li>date: match on the archive creation timestamp</li>
</ul><p>In case of a name pattern match, it uses pattern styles similar to the ones described by <b>borg help patterns</b>:</p> <dl> 
<dt><b>Identical match pattern, selector <b>id:</b> (default)</b></dt> 
<dd>Simple string match, must fully match exactly as given.</dd> 
<dt><b>Shell-style patterns, selector <b>sh:</b></b></dt> 
<dd>Match like on the shell, wildcards like <i>*</i> and <i>?</i> work.</dd> 
<dt><b>Regular expressions &lt;https://docs.python.org/3/library/re.html&gt;, selector <b>re:</b></b></dt> 
<dd>Full regular expression support. This is very powerful, but can also get rather complicated.</dd> 
<dt><b>Date patterns, selector <b>date:</b></b></dt> 
<dd>Match archives by creation timestamp. You can either match a single archive by passing its exact creation time, or all archives created within a given time interval. <p>To match a single archive by its exact creation time, use the forms:</p> </dd>
</dl> <ul> <li><b>YYYY-MM-DDTHH:MM:SS.ffffff</b>: ISO-8601-like date-time string</li> <li><b>@1735732800.123456</b>: UNIX timestamp</li>
</ul>
<p>To match a single archive, the pattern must specify the archive's complete creation timestamp, including any fractional seconds. Fractional-second patterns accept 1 to 6 digits.</p>
<p>To match all archives created within a given time interval, use the forms:</p> <ul> <li><b>YYYY</b>: match all archives created within the given year</li> <li><b>YYYY-MM</b>: within the given month</li> <li><b>YYYY-MM-DD</b>: on the given day</li> <li><b>YYYY-MM-DDTHH</b>: in the given hour</li> <li><b>YYYY-MM-DDTHH:MM</b>: in the given minute</li> <li><b>YYYY-MM-DDTHH:MM:SS</b>: in the given second</li> <li><b>@1735732800</b>: within the 1 second interval from the given UNIX timestamp</li>
</ul>
<p>The <b>T</b> date-time separator may also be written as a space, e.g. <b>date:2025-01-01 14:30</b>.</p>
<p>Date and time patterns match the interval implied by their precision, including the start and excluding the end. For example, <b>date:2026-06</b> matches archives created on or after <b>2026-06-01T00:00:00</b> and before <b>2026-07-01T00:00:00</b>.</p>
<p>Date and time patterns may include a timezone suffix: <b>Z</b> (UTC), <b>+HH:MM</b>, <b>-HH:MM</b>, or <b>[Region/City]</b>. Patterns without a timezone are interpreted in the local timezone. Unix timestamps are always UTC and do not accept a timezone suffix.</p>
<p>Be wary of Daylight Saving Time (DST) transitions, as they can make time intervals ambiguous or nonexistent. For example, named zones such as <b>[Europe/Berlin]</b> track DST, but the equivalent (winter) UTC offset of <b>+01:00</b> does not. Use UTC to avoid such issues.</p><p>Examples:</p> 
<pre># name match, id: style
borg delete --match-archives 'id:archive-with-crap'
borg delete -a 'id:archive-with-crap'  # same, using short option
borg delete -a 'archive-with-crap'  # same, because 'id:' is the default
# name match, sh: style
borg delete -a 'sh:home-kenny-*'
# name match, re: style
borg delete -a 're:pc[123]-home-(user1|user2)-2022-09-.*'
# archive id prefix match:
borg delete -a 'aid:d34db33f'
# host or user match
borg delete -a 'user:kenny'
borg delete -a 'host:kenny-pc'
# tags match (both lines match archives having TAG1 and TAG2)
borg delete -a 'tags:TAG1' -a 'tags:TAG2'
borg delete -a 'tags:TAG1,TAG2'
# archive creation date match
borg delete -a 'date:2025-01'
borg delete -a 'date:2025-01-01T14:30Z'
borg delete -a 'date:2025-01-01T09:30[America/New_York]'
</pre>
<h2>Author</h2>
<p>The Borg Collective</p>
