import { defineEnvVars } from '@sveltejs/kit/env';

// Read when the server starts, so one image works wherever the Go server is.
export const variables = defineEnvVars({
	API_ORIGIN: {
		description: 'Where the Go server answers',
		schema: (value) => value ?? 'http://localhost:8080'
	}
});
