---

title: "ikiwiki-calendar(1)"
name: "ikiwiki-calendar"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ikiwiki-calendar/"
description: "ikiwiki-calendar – create calendar archive pages"
---

<p>ikiwiki-calendar – create calendar archive pages</p> <h2>SYNOPSIS</h2>
<pre><code>ikiwiki-calendar [-f] your.setup [pagespec] [startyear [endyear]]</code></pre><h2>DESCRIPTION</h2>
<p>ikiwiki-calendar creates pages that use the ikiwiki/directive/calendar directive, allowing the archives to be browsed one month at a time, with calendar-based navigation.</p>
<p>You must specify the setup file for your wiki. The pages will be created inside its srcdir, beneath the archivebase directory used by the calendar plugin (default &quot;archives&quot;).</p>
<p>To control which pages are included on the calendars, a ikiwiki/PageSpec can be specified. The default is all pages, or the pages specified by the comments_pagespec setting in the config file. A pagespec can also be specified on the command line. To limit it to only posts in a blog, use something like &quot;posts/* and !*/Discussion&quot;.</p>
<p>It defaults to creating calendar pages for the current year. If you specify a year, it will create pages for that year. Specify a second year to create pages for a span of years.</p>
<p>Existing pages will not be overwritten by this command by default. Use the -f switch to force it to overwrite any existing pages.</p> <h2>CRONTAB</h2>
<p>While this command only needs to be run once a year to update the archive pages for each new year, you are recommended to set up a cron job to run it daily, at midnight. Then it will also update the calendars to highlight the current day.</p>
<p>An example crontab:</p>
<p> <br/> 0 0 * * * ikiwiki-calendar ~/ikiwiki.setup 'posts/* and !*/Discussion'</p> <h2>TEMPLATES</h2>
<p>This command uses two templates to generate the pages, calendarmonth.tmpl and calendaryear.tmpl.</p> <h2>plugins/calendar setup option</h2>
<p>Most of the goals of this command can be replaced by setting up calendar_autocreate setup option (of plugin plugins/calendar), and running ikiwiki --setup you.setup. The only thing that ikiwiki-calendar can do and that ikiwiki cannot is forcing page generation (using -f switch).</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@ikiwiki.info&gt;</p>
