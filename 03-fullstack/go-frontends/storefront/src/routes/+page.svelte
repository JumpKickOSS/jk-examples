<script lang="ts">
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<h1>storefront</h1>
<p>The Go server says: {data.message}</p>
