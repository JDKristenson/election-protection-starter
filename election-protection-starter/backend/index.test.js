const request = require('supertest');
const app = require('./index');

describe('GET /', () => {
  it('should respond with "Hello from the backend!"', async () => {
    const response = await request(app).get('/');
    expect(response.statusCode).toBe(200);
    expect(response.text).toBe('Hello from the backend!');
  });
});

describe('POST /api/chat', () => {
  it('should respond with a mock response', async () => {
    const message = 'This is a test message.';
    const response = await request(app)
      .post('/api/chat')
      .send({ message });

    expect(response.statusCode).toBe(200);
    expect(response.body).toEqual({
      response: `You said: "${message}". This is a mock response.`
    });
  });
});
