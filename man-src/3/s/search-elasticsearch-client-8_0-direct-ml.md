---
title: "Search::Elasticsearch::Client::8_0::Direct::ML(3)"
name: "search-elasticsearch-client-8_0-direct-ml"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-ml/"
description: "Search::Elasticsearch::Client::8_0::Direct::ML – Plugin providing ML API for Search::Elasticsearch 8.x"
---

<p>Search::Elasticsearch::Client::8_0::Direct::ML – Plugin providing ML API for Search::Elasticsearch 8.x</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = $es-&gt;ml-&gt;start_datafeed(...)</code></pre><h3>DESCRIPTION</h3><p>This class extends the Search::Elasticsearch client with an "ml" namespace, to support the Machine Learning APIs &lt;https://www.elastic.co/guide/en/x-pack/7.0/xpack-ml.html&gt;.</p><p>The full documentation for the ML feature is available here: &lt;https://www.elastic.co/guide/en/x-pack/7.0/xpack-ml.html&gt;</p><h2>DATAFEED METHODS</h2> <h3>put_datafeed()</h3>
<pre>    $response = $es-&gt;ml-&gt;put_datafeed(
        datafeed_id =&gt; $id      # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The put_datafeed() method enables you to instantiate a datafeed.</p>
<p>See the put_datafeed docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-put-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>delete_datafeed()</h3>
<pre>    $response = $es-&gt;xpack-&gt;ml-&gt;delete_datafeed(
        datafeed_id =&gt; $id      # required
    )
</pre>
<p>The delete_datafeed() method enables you to delete a datafeed.</p>
<p>See the delete_datafeed docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;force&quot;, <br/> &quot;human&quot;</p> <h3>start_datafeed()</h3>
<pre>    $response = $es-&gt;ml-&gt;start_datafeed(
        datafeed_id =&gt; $id      # required
    )
</pre>
<p>The start_datafeed() method enables you to start a datafeed.</p>
<p>See the start_datafeed docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-start-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;start&quot;, <br/> &quot;timeout&quot;</p> <h3>stop_datafeed()</h3>
<pre>    $response = $es-&gt;ml-&gt;stop_datafeed(
        datafeed_id =&gt; $id      # required
    )
</pre>
<p>The stop_datafeed() method enables you to stop a datafeed.</p>
<p>See the stop_datafeed docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-stop-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_datafeeds&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;force&quot;, <br/> &quot;human&quot;, <br/> &quot;timeout&quot;</p> <h3>get_datafeeds()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_datafeeds(
        datafeed_id =&gt; $id      # optional
    )
</pre>
<p>The get_datafeeds() method enables you to retrieve configuration information for datafeeds.</p>
<p>See the get_datafeeds docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_datafeeds&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_datafeed_stats()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_datafeed_stats(
        datafeed_id =&gt; $id      # optional
    )
</pre>
<p>The get_datafeed_stats() method enables you to retrieve configuration information for datafeeds.</p>
<p>See the get_datafeed_stats docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-datafeed-stats.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_datafeeds&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>preview_datafeed()</h3>
<pre>    $response = $es-&gt;ml-&gt;preview_datafeed(
        datafeed_id =&gt; $id      # required
    )
</pre>
<p>The preview_datafeed() method enables you to preview a datafeed.</p>
<p>See the preview_datafeed docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-preview-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>update_datafeed()</h3>
<pre>    $response = $es-&gt;ml-&gt;update_datafeed(
        datafeed_id =&gt; $id      # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The update_datafeed() method enables you to update certain properties of a datafeed.</p>
<p>See the update_datafeed docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-update-datafeed.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>JOB METHODS</h2> <h3>put_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;put_job(
        job_id =&gt; $id           # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The put_job() method enables you to instantiate a job.</p>
<p>See the put_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-put-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>delete_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_job(
        job_id =&gt; $id           # required
    )
</pre>
<p>The delete_job() method enables you to delete a job.</p>
<p>See the delete_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;force&quot;, <br/> &quot;human&quot;, <br/> &quot;wait_for_completion&quot;</p> <h3>open_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;open_job(
        job_id =&gt; $id           # required
    )
</pre>
<p>The open_job() method enables you to open a closed job.</p>
<p>See the open_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-open-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>close_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;close_job(
        job_id =&gt; $id           # required
    )
</pre>
<p>The close_job() method enables you to close an open job.</p>
<p>See the close_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-close-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_jobs&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;force&quot;, <br/> &quot;human&quot;, <br/> &quot;timeout&quot;</p> <h3>get_jobs()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_jobs(
        job_id =&gt; $id           # optional
    )
</pre>
<p>The get_jobs() method enables you to retrieve configuration information for jobs.</p>
<p>See the get_jobs docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_jobs&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_job_stats()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_jobs_stats(
        job_id =&gt; $id           # optional
    )
</pre>
<p>The get_jobs_stats() method enables you to retrieve usage information for jobs.</p>
<p>See the get_job_statss docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-job-stats.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_jobs&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>flush_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;flush_job(
        job_id =&gt; $id           # required
    )
</pre>
<p>The flush_job() method forces any buffered data to be processed by the job.</p>
<p>See the flush_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-flush-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;advance_time&quot;, <br/> &quot;calc_interm&quot;, <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;skip_time&quot;, <br/> &quot;start&quot;</p> <h3>post_data()</h3>
<pre>    $response = $es-&gt;ml-&gt;post_data(
        job_id =&gt; $id           # required
        body   =&gt; [data]        # required
    )
</pre>
<p>The post_data() method enables you to send data to an anomaly detection job for analysis.</p>
<p>See the post_data docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-post-data.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;reset_end&quot;, <br/> &quot;reset_start&quot;</p> <h3>update_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;update_job(
        job_id =&gt; $id           # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The update_job() method enables you to update certain properties of a job.</p>
<p>See the update_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-update-job.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>&quot;delete_expired_data&quot;</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_expired_data(
    )
</pre>
<p>The delete_expired_data() method deletes expired machine learning data.</p>
<p>See the delete_expired_data docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-expired-data.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>CALENDAR METHODS</h2> <h3>put_calendar()</h3>
<pre>    $response = $es-&gt;ml-&gt;put_calendar(
        calendar_id =&gt; $id      # required
        body        =&gt; {...}    # optional
    )
</pre>
<p>The put_calendar() method creates a new calendar.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the put calendar docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-put-calendar.html&gt; for more information.</p> <h3>delete_calendar()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_calendar(
        calendar_id =&gt; $id      # required
    )
</pre>
<p>The delete_calendar() method deletes the specified calendar</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the delete_calendar docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-calendar.html&gt; for more information.</p> <h3>put_calendar_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;put_calendar_job(
        calendar_id =&gt; $id,     # required
        job_id      =&gt; $id      # required
    )
</pre>
<p>The put_calendar_job() method adds a job to a calendar.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the put_calendar_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-put-calendar-job.html&gt; for more information.</p> <h3>delete_calendar_job()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_calendar_job(
        calendar_id =&gt; $id,     # required
        job_id      =&gt; $id      # required
    )
</pre>
<p>The delete_calendar_job() method deletes a job from a calendar.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the delete_calendar_job docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-calendar-job.html&gt; for more information.</p> <h3>put_calendar_event()</h3>
<pre>    $response = $es-&gt;ml-&gt;post_calendar_events(
        calendar_id =&gt; $id,     # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The post_calendar_events() method adds scheduled events to a calendar.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the post_calendar_events docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-post-calendar-events.html&gt; for more information.</p> <h3>delete_calendar_event()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_calendar_event(
        calendar_id =&gt; $id,     # required
        event_id    =&gt; $id      # required
    )
</pre>
<p>The delete_calendar_event() method deletes an event from a calendar.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the delete_calendar_event docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-calendar-event.html&gt; for more information.</p> <h3>get_calendars()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_calendars(
        calendar_id =&gt; $id,     # optional
    )
</pre>
<p>The get_calendars() method returns the specified calendar or all calendars.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;size&quot;</p>
<p>See the get_calendars docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-calendar-event.html&gt; for more information.</p> <h3>get_calendar_events()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_calendar_events(
        calendar_id =&gt; $id,     # required
    )
</pre>
<p>The get_calendar_events() method retrieves events from a calendar.</p>
<p>Query string parameters: <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;job_id&quot;, <br/> &quot;size&quot;, <br/> &quot;start&quot;</p>
<p>See the get_calendar_events docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-calendar-event.html&gt; for more information.</p> <h2>FILTER METHODS</h2> <h3>put_filter()</h3>
<pre>    $response = $es-&gt;ml-&gt;put_filter(
        filter_id   =&gt; $id,     # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The put_filter() method creates a named filter.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the put_filter docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-put-filter.html&gt; for more information.</p> <h3>update_filter()</h3>
<pre>    $response = $es-&gt;ml-&gt;update_filter(
        filter_id   =&gt; $id,     # required
        body        =&gt; {...}    # required
    )
</pre>
<p>The update_filter() method updates the description of a filter, adds items, or removes items.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the update_filter docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-update-filter.html&gt; for more information.</p> <h3>get_filters()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_filters(
        filter_id   =&gt; $id,     # optional
    )
</pre>
<p>The get_filters() method retrieves a named filter or all filters.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;size&quot;</p>
<p>See the get_filters docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-filters.html&gt; for more information.</p> <h3>delete_filter()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_filter(
        filter_id   =&gt; $id,     # required
    )
</pre>
<p>The delete_filter() method deletes a named filter.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the delete_filters docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-filter.html&gt; for more information.</p> <h2>FORECAST METHODS</h2> <h3>forecast()</h3>
<pre>    $response = $es-&gt;ml-&gt;forecast(
        job_id      =&gt; $id      # required
    )
</pre>
<p>The forecast() method enables you to create a new forecast</p>
<p>See the forecast docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-forecast.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;duration&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expires_in&quot;, <br/> &quot;human&quot;</p> <h3>delete_forecast()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_forecast(
        forecast_id =&gt; $id,     # required
        job_id      =&gt; $id      # required
    )
</pre>
<p>The delete_forecast() method enables you to delete an existing forecast.</p>
<p>See the delete_forecast docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-forecast.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_forecasts&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;timeout&quot;</p> <h2>MODEL SNAPSHOT METHODS</h2> <h3>delete_model_snapshot()</h3>
<pre>    $response = $es-&gt;ml-&gt;delete_model_snapshot(
        snapshot_id =&gt; $id      # required
    )
</pre>
<p>The delete_model_snapshot() method enables you to delete an existing model snapshot.</p>
<p>See the delete_model_snapshot docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-delete-snapshot.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>get_model_snapshots()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_model_snapshots(
        job_id      =&gt; $job_id,         # required
        snapshot_id =&gt; $snapshot_id     # optional
    )
</pre>
<p>The get_model_snapshots() method enables you to retrieve information about model snapshots.</p>
<p>See the get_model_snapshots docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-snapshot.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;desc&quot;, <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;start&quot;</p> <h3>revert_model_snapshot()</h3>
<pre>    $response = $es-&gt;ml-&gt;revert_model_snapshot(
        job_id      =&gt; $job_id,         # required
        snapshot_id =&gt; $snapshot_id     # required
    )
</pre>
<p>The revert_model_snapshots() method enables you to revert to a specific snapshot.</p>
<p>See the revert_model_snapshot docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-revert-snapshot.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;delete_intervening_results&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h3>update_model_snapshot()</h3>
<pre>    $response = $es-&gt;ml-&gt;update_model_snapshot(
        job_id      =&gt; $job_id,         # required
        snapshot_id =&gt; $snapshot_id     # required
    )
</pre>
<p>The update_model_snapshots() method enables you to update certain properties of a snapshot.</p>
<p>See the update_model_snapshot docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-update-snapshot.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>RESULT METHODS</h2> <h3>get_buckets()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_buckets(
        job_id      =&gt; $job_id,         # required
        timestamp   =&gt; $timestamp       # optional
    )
</pre>
<p>The get_buckets() method enables you to retrieve job results for one or more buckets.</p>
<p>See the get_buckets docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-bucket.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;anomaly_score&quot;, <br/> &quot;desc&quot;, <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;exclude_interim&quot;, <br/> &quot;expand&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;start&quot;</p> <h3>get_overall_buckets()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_overall_buckets(
        job_id      =&gt; $job_id,         # required
    )
</pre>
<p>The get_overall_buckets() method retrieves overall bucket results that summarize the bucket results of multiple jobs.</p>
<p>See the get_overall_buckets docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-overall-buckets.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_jobs&quot;, <br/> &quot;bucket_span&quot;, <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;exclude_interim&quot;, <br/> &quot;human&quot;, <br/> &quot;overall_score&quot;, <br/> &quot;start&quot;, <br/> &quot;top_n&quot;</p> <h3>get_categories()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_categories(
        job_id      =&gt; $job_id,         # required
        category_id =&gt; $category_id     # optional
    )
</pre>
<p>The get_categories() method enables you to retrieve job results for one or more categories.</p>
<p>See the get_categories docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-category.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;size&quot;</p> <h3>get_influencers()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_influencers(
        job_id      =&gt; $job_id,         # required
    )
</pre>
<p>The get_influencers() method enables you to retrieve job results for one or more influencers.</p>
<p>See the get_influencers docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-influencer.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;desc&quot;, <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;exclude_interim&quot;, <br/> &quot;expand&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;influencer_score&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;start&quot;</p> <h3>get_records()</h3>
<pre>    $response = $es-&gt;ml-&gt;get_records(
        job_id      =&gt; $job_id,         # required
    )
</pre>
<p>The get_records() method enables you to retrieve anomaly records for a job.</p>
<p>See the get_records docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-get-record.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;desc&quot;, <br/> &quot;end&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;exclude_interim&quot;, <br/> &quot;expand&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;record_score&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;start&quot;</p> <h2>FILE STRUCTURE METHODS</h2> <h3>&quot;find_file_structure&quot;</h3>
<pre>    $response = $es-&gt;ml-&gt;find_file_structure(
        body    =&gt; { ... },         # required
    )
</pre>
<p>The find_file_structure() method finds the structure of a text file which contains data that is suitable to be ingested into Elasticsearch.</p>
<p>See the find_file_structure docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-find-file-structure.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;charset&quot;, <br/> &quot;column_names&quot;, <br/> &quot;delimiter&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;explain&quot;, <br/> &quot;format&quot;, <br/> &quot;grok_pattern&quot;, <br/> &quot;has_header_row&quot;, <br/> &quot;human&quot;, <br/> &quot;lines_to_sample&quot;, <br/> &quot;quote&quot;, <br/> &quot;should_trim_fields&quot;, <br/> &quot;timeout&quot;, <br/> &quot;timestamp_field&quot;, <br/> &quot;timestamp_format&quot;</p> <h2>INFO METHODS</h2> <h3>&quot;info&quot;</h3>
<pre>    $response = $es-&gt;ml-&gt;info();
</pre>
<p>The info() method returns defaults and limits used by machine learning.</p>
<p>See the find_file_structure docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/get-ml-info.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p> <h2>UPGRADE METHODS</h2> <h3>&quot;set_upgrade_mode&quot;</h3>
<pre>    $response = $es-&gt;ml-&gt;set_upgrade_mode();
</pre>
<p>The set_upgrade_mode() method sets a cluster wide &quot;upgrade_mode&quot; setting that prepares machine learning indices for an upgrade.</p>
<p>See the set_upgrade_mode docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/ml-set-upgrade-mode.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;enabled&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;timeout&quot;</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
