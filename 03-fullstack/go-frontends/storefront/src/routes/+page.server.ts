import { API_ORIGIN } from '$app/env/private';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch }) => {
	const res = await fetch(`${API_ORIGIN}/api/hello`);
	const hello: { message: string } = await res.json();
	return { message: hello.message };
};
